"""Backlog MEDIUM/LOW da auditoria: correções de robustez e correção fina."""

from datetime import UTC, datetime, timedelta
from pathlib import Path
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest

from bank_advanced import AdvancedBanking
from bank_core import (
    AuthenticationError,
    BankDatabase,
    BankError,
    BankingCore,
    LedgerService,
    ModuleIntegrationService,
    SecurityService,
)
from bank_observability import TRACER, correlation
from bank_openfinance import OpenFinanceService
from bank_pix import PixService

PASSWORD = "Senha#Forte2024!"


def test_make_clean_removes_build_outputs_without_deleting_bank_data(tmp_path):
    make = shutil.which("make")
    if make is None:
        pytest.skip("GNU make is required to exercise the clean target")

    for name in ("BANKACCT.DAT", "BANKTRAN.DAT", "BANKAUDT.LOG", "BANKREP.TXT"):
        (tmp_path / name).write_text("sentinel", encoding="utf-8")
    output = tmp_path / "bin"
    output.mkdir()
    (output / "bankmain").write_text("build output", encoding="utf-8")
    makefile = Path(__file__).resolve().parents[2] / "Makefile"

    subprocess.run([make, "-f", str(makefile), "clean"], cwd=tmp_path, check=True, capture_output=True)

    for name in ("BANKACCT.DAT", "BANKTRAN.DAT", "BANKAUDT.LOG", "BANKREP.TXT"):
        assert (tmp_path / name).read_text(encoding="utf-8") == "sentinel"
    assert not output.exists()


def test_clean_recipe_only_targets_the_build_directory():
    makefile = Path(__file__).resolve().parents[2] / "Makefile"
    lines = makefile.read_text(encoding="utf-8").splitlines()
    start = lines.index("clean:") + 1
    end = next(
        index for index in range(start, len(lines)) if lines[index] and not lines[index].startswith("\t")
    )
    recipe = [line.strip() for line in lines[start:end] if line.startswith("\t")]
    assert recipe == ["rm -rf $(BINDIR)"]


def test_concurrent_reversals_cannot_exceed_the_original_transaction(tmp_path):
    db = BankDatabase(tmp_path / "reversal-race.db")
    ledger = LedgerService(db)
    ledger.create_account("9301", "owner-a", initial_balance="1000")
    ledger.create_account("9302", "owner-b", initial_balance="200")
    original = ledger.transfer("9301", "9302", "100", "original-transfer")

    gate = Barrier(2)
    post = ledger.post

    def synchronized_post(*args, **kwargs):
        gate.wait(timeout=10)
        return post(*args, **kwargs)

    ledger.post = synchronized_post

    def reverse(key):
        try:
            return ledger.reverse(original, key, "100")
        except BankError as exc:
            return exc.code

    with ThreadPoolExecutor(max_workers=2) as pool:
        outcomes = list(pool.map(reverse, ("reverse-a", "reverse-b")))
    ledger.post = post

    with db.connect() as con:
        reversed_cents = con.execute(
            """SELECT COALESCE(SUM(CAST(json_extract(metadata,'$.reversed_cents') AS INTEGER)),0)
               FROM ledger_transactions WHERE original_transaction_id=?""",
            (original,),
        ).fetchone()[0]
    assert outcomes.count("INVALID_REVERSAL") == 1
    assert sum(isinstance(outcome, str) and outcome != "INVALID_REVERSAL" for outcome in outcomes) == 1
    assert reversed_cents == 10_000
    assert ledger.account("9301")["ledger_balance_cents"] == 100_000
    db.close_pool()


@pytest.fixture
def core(tmp_path):
    bank = BankingCore(tmp_path / "backlog.db")
    bank.ledger.create_account("8001", "dono", initial_balance="1000")
    return bank


def test_totp_code_cannot_be_replayed(core):
    """A janela de ±1 passo mantinha um código observado válido por 90 s."""
    user = core.security.create_user("comtotp", PASSWORD)
    secret = core.security.enable_totp(user)["secret"]
    code = SecurityService.totp(secret)
    assert core.security.authenticate("comtotp", PASSWORD, totp_code=code)
    with pytest.raises(AuthenticationError):
        core.security.authenticate("comtotp", PASSWORD, totp_code=code)


def test_recovery_code_works_as_second_factor(core):
    """Os códigos eram emitidos mas nenhum fluxo os aceitava."""
    user = core.security.create_user("recupera", PASSWORD)
    codes = core.security.enable_totp(user)["recovery_codes"]
    assert core.security.authenticate("recupera", PASSWORD, totp_code=codes[0])
    with pytest.raises(AuthenticationError):
        core.security.authenticate("recupera", PASSWORD, totp_code=codes[0])
    assert core.security.authenticate("recupera", PASSWORD, totp_code=codes[1])


def test_password_reset_requests_are_rate_limited(core):
    core.security.create_user("alvo", PASSWORD)
    for _ in range(SecurityService.RESET_REQUESTS_PER_HOUR):
        core.security.request_password_reset("alvo", "alvo@example.com")
    with pytest.raises(AuthenticationError) as exc:
        core.security.request_password_reset("alvo", "alvo@example.com")
    assert exc.value.code == "RESET_RATE_LIMITED"


def test_unknown_user_reset_stays_silent_and_unthrottled(core):
    """Resposta uniforme: o rate limit não pode virar oráculo de existência."""
    for _ in range(SecurityService.RESET_REQUESTS_PER_HOUR + 2):
        assert core.security.request_password_reset("inexistente", "x@example.com") is None


def test_approve_returns_the_state_it_just_wrote(core):
    solicitante = core.security.create_user("sol", PASSWORD, roles=("MANAGER",))
    aprovador = core.security.create_user("apr", PASSWORD, roles=("MANAGER",))
    approval = core.security.request_approval("LIMIT_INCREASE", "8001", {"limite": "5000"}, solicitante)
    result = core.security.approve(approval, aprovador)
    assert result["state"] == "APPROVED"
    assert result["approved_by"] == aprovador
    assert result["payload"] == {"limite": "5000"}


def test_monthly_recurrence_returns_to_the_contracted_day():
    """Cair em fevereiro não pode mover o vencimento em definitivo."""
    moment = "2026-01-31T10:00:00+00:00"
    days = []
    for _ in range(4):
        moment = ModuleIntegrationService._next_run(moment, "MONTHLY", 31)
        days.append(moment[:10])
    assert days == ["2026-02-28", "2026-03-31", "2026-04-30", "2026-05-31"]


def test_failed_job_backs_off_instead_of_retrying_immediately(tmp_path):
    db = BankDatabase(tmp_path / "jobs.db")
    ledger = LedgerService(db)
    modules = ModuleIntegrationService(db, ledger)
    past = (datetime.now(UTC) - timedelta(minutes=1)).isoformat()
    job = modules.schedule("CASHBACK", {"module": "M", "account_number": "inexistente", "amount": "10"}, past)
    assert modules.run_due() == {"processed": 0, "failed": 1}
    with db.connect() as con:
        row = con.execute("SELECT attempts,next_run_at FROM scheduled_jobs WHERE job_id=?", (job,)).fetchone()
    assert row["attempts"] == 1
    assert datetime.fromisoformat(row["next_run_at"]) > datetime.now(UTC)
    assert modules.run_due() == {"processed": 0, "failed": 0}
    db.close_pool()


def test_retry_delay_grows_and_is_capped():
    delays = [ModuleIntegrationService.retry_at(n) for n in (1, 2, 10)]
    moments = [datetime.fromisoformat(d) for d in delays]
    assert moments[0] < moments[1] < moments[2]
    assert moments[2] <= datetime.now(UTC) + timedelta(hours=1, seconds=5)


def test_statement_is_paginated(tmp_path):
    db = BankDatabase(tmp_path / "ext.db")
    ledger = LedgerService(db)
    ledger.create_account("9101", "dono", initial_balance="1000")
    ledger.create_account("9102", "outro", initial_balance="0")
    advanced = AdvancedBanking(db, ledger)
    for index in range(6):
        ledger.transfer("9101", "9102", "1", f"t{index}")
    today = datetime.now(UTC).date().isoformat()
    page = advanced.accounts.statement("9101", today, today, limit=2)
    assert len(page) == 2
    assert len(advanced.accounts.statement("9101", today, today, limit=2, offset=2)) == 2
    db.close_pool()


def test_open_finance_share_limit_is_capped(tmp_path):
    db = BankDatabase(tmp_path / "share.db")
    ledger = LedgerService(db)
    ledger.create_account("9201", "user-1", initial_balance="10")
    service = OpenFinanceService(db, ledger)
    client = service.create_client("agg", {"TRANSACTIONS_READ"})
    consent = service.create_consent("user-1", client["client_id"], {"TRANSACTIONS_READ"})
    service.authenticate_consent(consent, "user-1")
    service.confirm_consent(consent, "user-1")
    result = service.share(consent, client["client_id"], "TRANSACTIONS_READ", "corr-1", {"limit": 10**9})
    assert len(result["data"]) <= OpenFinanceService.MAX_SHARE_LIMIT
    db.close_pool()


def test_webhook_delivery_reports_sandbox_mode(tmp_path):
    db = BankDatabase(tmp_path / "wh.db")
    ledger = LedgerService(db)
    pix = PixService(db, ledger)
    pix.queue_webhook("PIX_CONFIRMED", {"x": 1})
    assert pix.deliver_webhooks() == {"sent": 1, "failed": 0, "mode": "SANDBOX"}
    db.close_pool()


def test_webhook_transport_failure_is_retried_then_parked(tmp_path):
    db = BankDatabase(tmp_path / "wh2.db")
    ledger = LedgerService(db)
    pix = PixService(db, ledger)
    identifier = pix.queue_webhook("PIX_CONFIRMED", {"x": 1})

    def failing(url, payload, signature):
        raise ConnectionError("destino fora do ar")

    for _ in range(PixService.MAX_WEBHOOK_ATTEMPTS):
        pix.deliver_webhooks(transport=failing)
    with db.connect() as con:
        state = con.execute("SELECT state FROM pix_webhooks WHERE webhook_id=?", (identifier,)).fetchone()[0]
    assert state == "FAILED"
    db.close_pool()


def test_webhook_transport_success_marks_sent(tmp_path):
    db = BankDatabase(tmp_path / "wh3.db")
    ledger = LedgerService(db)
    pix = PixService(db, ledger)
    pix.queue_webhook("PIX_CONFIRMED", {"x": 1})
    entregues = []
    result = pix.deliver_webhooks(transport=lambda url, payload, signature: entregues.append(url))
    assert result == {"sent": 1, "failed": 0, "mode": "TRANSPORT"} and entregues
    db.close_pool()


def test_unknown_engine_state_is_a_domain_error(tmp_path):
    db = BankDatabase(tmp_path / "eng.db")
    ledger = LedgerService(db)
    advanced = AdvancedBanking(db, ledger)
    transaction = advanced.transactions.create("TEST", "idem-1", "Teste", "10")
    with db.transaction() as con:
        con.execute(
            "UPDATE transaction_details SET engine_state='ESTADO_INVENTADO' WHERE transaction_id=?",
            (transaction,),
        )
    with pytest.raises(BankError) as exc:
        advanced.transactions.transition(transaction, "AUTHORIZED")
    assert exc.value.code == "UNKNOWN_STATE"
    db.close_pool()


def test_otlp_export_matches_the_specification():
    TRACER.reset()
    with correlation("abc"):
        with TRACER.start("op", **{"http.status_code": 200, "ok": True, "ratio": 0.5}):
            pass
    payload = TRACER.export_otlp("banco-teste")
    resource = payload["resourceSpans"][0]
    assert {"key": "service.name", "value": {"stringValue": "banco-teste"}} in resource["resource"][
        "attributes"
    ]
    span = resource["scopeSpans"][0]["spans"][0]
    assert len(span["traceId"]) == 32 and len(span["spanId"]) == 16
    assert int(span["endTimeUnixNano"]) >= int(span["startTimeUnixNano"])
    assert span["status"]["code"] == 1
    tipos = {a["key"]: next(iter(a["value"])) for a in span["attributes"]}
    assert tipos == {"http.status_code": "intValue", "ok": "boolValue", "ratio": "doubleValue"}


def test_otlp_marks_failed_spans_as_error():
    TRACER.reset()
    with pytest.raises(RuntimeError):
        with TRACER.start("falha"):
            raise RuntimeError("x")
    span = TRACER.export_otlp()["resourceSpans"][0]["scopeSpans"][0]["spans"][0]
    assert span["status"]["code"] == 2
