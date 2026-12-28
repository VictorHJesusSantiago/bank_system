# ADR-001: Retire legacy financial operations behind a secure ledger boundary

- Status: Proposed
- Date: 2026-11-26
- Owners: banking platform maintainers

## Context

The repository has two financial execution paths. The Python core provides sessions, role checks, account access controls, and transactional ledger operations. The legacy COBOL path authenticates at the front door but does not carry a validated identity or account permissions into each module. Direct financial commands in `bank_core_cli.py` also have no session requirement. Separately, `BANKTRF.cob` persists the debit and credit with independent indexed-file rewrites; a process crash between them can leave an unbalanced transfer.

These paths make the repository unsafe for multi-user or production financial use. A local patch to the menu or login does not establish authorization or crash atomicity for every operation.

## Decision

Do not claim these architectural risks are fixed. Migrate financial commands to one authenticated service boundary that validates a live session, role, and account ownership for every operation, and records each transfer as one atomic ledger transaction. The COBOL modules must call that boundary and must stop writing financial `.DAT` records directly before the legacy path can be considered safe.

Until the migration is complete, retain the repository's documented demo/local-only limitation and do not expose the legacy programs to untrusted or multi-user callers.

## Migration plan

1. Define a stable operation contract carrying the session identifier, request ID, actor, source/destination accounts, amount, and reason.
2. Add deny-by-default authorization checks for each operation, including account ownership and privileged adjustments; log actor and decision to the append-only audit stream.
3. Route COBOL operations through the Python core adapter (or a dedicated local service) and reject calls without a validated, unrevoked session.
4. Move transfer persistence to the SQLite ledger transaction boundary with idempotency keys and a durable audit/outbox record in the same transaction.
5. Add negative authorization tests and crash/fault-injection tests around debit, credit, and retries; verify that balances and ledger entries remain consistent.
6. Import or reconcile legacy `.DAT` records, run read-only parity checks, and switch the COBOL path to read through the core.
7. Remove direct COBOL write access to financial files only after reconciliation and rollback procedures are proven.

## Rollback and safeguards

Before cutover, take a verified backup and freeze legacy writes. If parity checks fail, keep the legacy system read-only and restore the last verified snapshot; do not resume simultaneous writes to the legacy files and SQLite ledger. Any rollback must preserve the audit trail and record the reason and operator.

## Acceptance criteria

- Every financial command rejects missing, expired, revoked, or unauthorized sessions.
- A user cannot operate on an account outside their grants, including through COBOL or direct CLI entry points.
- Transfer fault injection at every persistence boundary leaves either the complete transfer or no transfer.
- Duplicate request IDs do not apply a transfer twice.
- Audit records cannot be deleted from the application menu and are archived with restricted write access.
- Documentation and operations explicitly state whether the legacy path remains enabled.
