<div align="center">

**🌐 Selecione o Idioma / Choose Language / Elija el Idioma**

[![🇺🇸 English](https://img.shields.io/badge/🇺🇸%20English-README.md-005CA5?style=for-the-badge)](README.md)&nbsp;&nbsp;&nbsp;[![🇧🇷 Português](https://img.shields.io/badge/🇧🇷%20Português-Atual-009C3B?style=for-the-badge)](README_PT.md)&nbsp;&nbsp;&nbsp;[![🇪🇸 Español](https://img.shields.io/badge/🇪🇸%20Español-README__ES.md-C60B1E?style=for-the-badge)](README_ES.md)

</div>

---

<div align="center">

<!-- ═══════════════════════════════════════════════════════════════════════════ -->
<!--                              HEADER BANNER                                -->
<!-- ═══════════════════════════════════════════════════════════════════════════ -->

```
██████╗  █████╗ ███╗   ██╗ ██████╗ ██████╗      ██████╗ ██████╗ ██████╗  ██████╗ ██╗
██╔══██╗██╔══██╗████╗  ██║██╔════╝██╔═══██╗    ██╔════╝██╔═══██╗██╔══██╗██╔═══██╗██║
██████╔╝███████║██╔██╗ ██║██║     ██║   ██║    ██║     ██║   ██║██████╔╝██║   ██║██║
██╔══██╗██╔══██║██║╚██╗██║██║     ██║   ██║    ██║     ██║   ██║██╔══██╗██║   ██║██║
██████╔╝██║  ██║██║ ╚████║╚██████╗╚██████╔╝    ╚██████╗╚██████╔╝██████╔╝╚██████╔╝███████╗
╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═════╝      ╚═════╝ ╚═════╝ ╚═════╝  ╚═════╝ ╚══════╝
                         Sistema Bancário Enterprise em GnuCOBOL
```

---

[![GnuCOBOL](https://img.shields.io/badge/GnuCOBOL-3.x-005CA5?style=for-the-badge&logo=gnu&logoColor=white)](https://gnucobol.sourceforge.io/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![tkinter](https://img.shields.io/badge/GUI-tkinter-FF6B35?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/tkinter.html)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20WSL2-FCC624?style=for-the-badge&logo=linux&logoColor=black)](https://ubuntu.com/)
[![ISAM](https://img.shields.io/badge/Storage-ISAM%20Indexed-6DB33F?style=for-the-badge&logo=databricks&logoColor=white)]()
[![License](https://img.shields.io/badge/Licença-Educacional-8B5CF6?style=for-the-badge)]()
[![Status](https://img.shields.io/badge/Status-Production%20Ready-10B981?style=for-the-badge&logo=checkmarx&logoColor=white)]()

<br/>

> **Um sistema bancário completo, robusto e de nível enterprise**
> desenvolvido em COBOL legado moderno com interface gráfica Python e suíte de testes automatizados.

<br/>

![Módulos](https://img.shields.io/badge/Módulos-36-005CA5?style=flat-square)
![Operações](https://img.shields.io/badge/Operações-200%2B-10B981?style=flat-square)
![Arquivos ISAM](https://img.shields.io/badge/Arquivos%20ISAM-28-FF6B35?style=flat-square)
![Testes E2E](https://img.shields.io/badge/Testes%20E2E-Automatizados-8B5CF6?style=flat-square)
![Linhas COBOL](https://img.shields.io/badge/Linhas%20COBOL-13000%2B-FCC624?style=flat-square)

</div>

---

## 📑 Índice

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

<table>
<tr>
<td valign="top" width="50%">

**🏗️ Sistema**
- [Visão Geral](#-visão-geral)
- [Arquitetura do Sistema](#-arquitetura-do-sistema)
- [Stack Tecnológico](#-stack-tecnológico)
- [Padrões de Projeto](#-padrões-de-projeto-aplicados)
- [Estrutura do Projeto](#-estrutura-do-projeto)

**📦 Módulos**
- [BANKMAIN — Orquestrador](#-bankmain--orquestrador-principal)
- [BANKACCT — Contas](#-bankacct--gestão-de-contas)
- [BANKTRAN — Transações](#-banktran--processamento-de-transações)
- [BANKTRF — Transferências](#-banktrf--módulo-de-transferências)
- [BANKPAY — Pagamentos](#-bankpay--módulo-de-pagamentos)
- [BANKINV — Investimentos](#-bankinv--módulo-de-investimentos)
- [BANKCRM — Clientes](#-bankcrm--gestão-de-clientes)
- [BANKQRY — Consultas](#-bankqry--consultas-e-extratos)
- [BANKREP — Relatórios](#-bankrep--relatórios)
- [BANKADM — Administração](#-bankadm--administração)
- [BANKLOAN — Empréstimos](#-bankloan--empréstimos-e-financiamentos)
- [BANKCARD — Cartões](#-bankcard--gestão-de-cartões)
- [BANKSCHD — Agendamentos](#-bankschd--agendamentos)
- [BANKAUTH — Autenticação](#-bankauth--autenticação-e-2fa)
- [BANKHELP — Ajuda](#-bankhelp--central-de-ajuda)
- [bank\_export — Exportação](#-bank_export--exportação-multi-formato)
- [21 Módulos Adicionais (FX→Doações)](#-módulos-adicionais-fx-a-doações)

</td>
<td valign="top" width="50%">

**💼 Negócio**
- [Regras de Negócio](#-regras-de-negócio)
- [Requisitos Funcionais](#-requisitos-funcionais)
- [Requisitos Não-Funcionais](#-requisitos-não-funcionais)

**📐 Design**
- [Modelo de Dados](#-modelo-de-dados)
- [Fluxos do Sistema](#-fluxos-do-sistema)
- [Ciclo de Vida da Conta](#ciclo-de-vida-da-conta)
- [Fluxo de Transações](#fluxo-transações-tedpix)
- [Validação de CPF](#fluxo-de-validação-de-cpf)

**🔐 Segurança e Ops**
- [Segurança](#-segurança)
- [Instalação e Execução](#-instalação-e-execução)
- [Testes Automatizados](#-testes-automatizados)
- [Métricas e Monitoramento](#-métricas-e-monitoramento)
- [Limitações Conhecidas](#-limitações-conhecidas)

</td>
</tr>
</table>

---

</details>

## 🌟 Visão Geral

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

O **Banco COBOL S/A** é um sistema bancário completo e funcional implementado em **GnuCOBOL** (COBOL de código aberto moderno), demonstrando que linguagens legadas podem oferecer robustez, precisão financeira e arquitetura limpa comparáveis a sistemas modernos.

O sistema processa **depósitos, saques, transferências TED/DOC/PIX, pagamentos de boleto, investimentos e relatórios regulatórios**, tudo com persistência via arquivos **ISAM indexados** — o mesmo modelo usado em mainframes IBM por décadas.

### 🎯 Objetivos do Sistema

| Objetivo | Descrição |
|----------|-----------|
| 🏦 **Core Banking** | Ciclo completo de vida de contas correntes, poupança, salário e investimento |
| 💸 **Transações** | Processamento de débitos e créditos com trilha de auditoria completa |
| 📊 **Relatórios** | Balancetes, movimentação diária, relatórios regulatórios BCB |
| 🔐 **Segurança** | Validação CPF algoritmo real, bloqueio de contas, controle de status |
| 📈 **Investimentos** | CDB, LCI, LCA, Tesouro Direto e Fundos com cálculo real de IR |
| 🖥️ **GUI** | Python/tkinter com fluxos guiados, temas claro/escuro, Dashboard Canvas, gamificação, toasts, onboarding, barra de busca e painel de configurações |
| 📤 **Exportação** | Motor de exportação multi-formato: CSV, TXT, JSON, XML, HTML, Markdown, Excel, PDF |
| 🧪 **Qualidade** | Testes de regressão de aceitação E2E automatizados com pseudo-terminal |

---

</details>

## 🏗️ Arquitetura do Sistema

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### Diagrama de Módulos

```mermaid
flowchart TB
    subgraph UI["🖥️  CAMADA DE INTERFACE"]
        direction LR
        GUI["🪟 GUI Python\nbank_gui.py\n─────────────\ntkinter | threading\nQueue | subprocess"]
        CLI["⌨️ CLI Direto\n./bin/bankmain\n─────────────\nCOBOL DISPLAY\nCOBOL ACCEPT"]
    end

    subgraph ORCH["🏛️  ORQUESTRADOR"]
        MAIN["BANKMAIN.cob\n─────────────────────\n• Sessão e autenticação\n• Roteamento de módulos\n• Log de auditoria\n• Métricas de sessão"]
    end

    subgraph CORE["⚙️  MÓDULOS DE NEGÓCIO  (Dynamic CALL)"]
        direction TB
        ACCT["🏦 BANKACCT\nGestão de Contas\n────────────\nAbrir · Consultar\nBloquear · Encerrar\nTarifa Manutenção"]
        TRAN["💸 BANKTRAN\nTransações\n────────────\nDep · Saque · TED\nDOC · PIX · Boleto\nExtrato · Estorno"]
        TRF["↔️ BANKTRF\nTransferências\n────────────\nTED · DOC · PIX\nBusca CPF/Email/Tel"]
        PAY["💳 BANKPAY\nPagamentos\n────────────\nBoleto c/ DV\nMódulo 10"]
        INV["📈 BANKINV\nInvestimentos\n────────────\nCDB · LCI · LCA\nTesouro · Fundos\nSimulador · IR"]
        CRM["👥 BANKCRM\nClientes\n────────────\nCadastro completo\nPerfil de risco\nScore de crédito"]
        QRY["🔍 BANKQRY\nConsultas\n────────────\nExtrato 30 dias\nBusca por CPF\nBusca por número"]
        REP["📊 BANKREP\nRelatórios\n────────────\nBalancete · DRE\nMov. Diária · BCB\nTop Saldos"]
        ADM["⚙️ BANKADM\nAdministração\n────────────\nEstatísticas\nGestão de Log"]
    end

    subgraph DATA["💾  CAMADA DE DADOS  (ISAM / Sequential)"]
        direction LR
        ACCTDAT[("📋 BANKACCT.DAT\nContas\n─────────────\nOrg: INDEXED\nChave: NUM_CONTA\nAlt: CPF")]
        TRANDAT[("📋 BANKTRAN.DAT\nTransações\n─────────────\nOrg: INDEXED\nChave: TRANS_ID\ntimestamp-based")]
        CUSTDAT[("📋 BANKCUST.DAT\nClientes\n─────────────\nOrg: INDEXED\nChave: CLI_ID\nAlt: CPF")]
        LOG[("📜 BANKAUDT.LOG\nAudit Trail\n─────────────\nOrg: SEQUENTIAL\nAppend-only")]
        RPT[("📄 BANKREP.TXT\nRelatórios\n─────────────\nOrg: SEQUENTIAL\nExtend mode")]
    end

    subgraph COPY["📎  COPYBOOK COMPARTILHADO"]
        BANKDATA["BANKDATA.cpy\n──────────────────────────────\nWS-CONTA · WS-TRANSACAO · WS-CLIENTE\nWS-RETORNO · WS-INVESTIMENTO"]
    end

    GUI -->|"subprocess\nstdin/stdout"| CLI
    CLI --> MAIN
    MAIN -->|"CALL DYNAMIC"| ACCT & TRAN & TRF & PAY & INV & CRM & QRY & REP & ADM

    ACCT <-->|"I-O"| ACCTDAT
    TRAN <-->|"I-O"| ACCTDAT & TRANDAT
    TRF  <-->|"I-O"| ACCTDAT & TRANDAT
    PAY  <-->|"I-O"| ACCTDAT & TRANDAT
    CRM  <-->|"I-O"| CUSTDAT
    QRY  <-->|"INPUT"| ACCTDAT & TRANDAT
    REP  <-->|"INPUT"| ACCTDAT & TRANDAT
    REP  <-->|"EXTEND"| RPT
    MAIN <-->|"EXTEND"| LOG
    ADM  <-->|"INPUT"| ACCTDAT & TRANDAT & CUSTDAT

    COPY -.->|"COPY"| ACCT & TRAN & REP

    style UI fill:#1e3a5f,color:#fff,stroke:#4a90d9
    style ORCH fill:#1a3a1a,color:#fff,stroke:#4caf50
    style CORE fill:#3a1a1a,color:#fff,stroke:#e57373
    style DATA fill:#3a2a1a,color:#fff,stroke:#ffb74d
    style COPY fill:#2a1a3a,color:#fff,stroke:#ce93d8
```

### Camadas da Arquitetura

```mermaid
flowchart LR
    subgraph L1["🖥️ Apresentação"]
        A1["tkinter GUI"]
        A2["COBOL DISPLAY/ACCEPT"]
    end
    subgraph L2["🏛️ Aplicação"]
        B1["Service Orchestrator\nBANKMAIN"]
    end
    subgraph L3["⚙️ Domínio"]
        C1["Business Rules Layer\n9 módulos especializados"]
    end
    subgraph L4["💾 Infraestrutura"]
        D1["ISAM Files\n(BDB/VBISAM)"]
        D2["Sequential Files\n(LOG/TXT)"]
    end

    L1 --> L2 --> L3 --> L4

    style L1 fill:#1565C0,color:#fff
    style L2 fill:#2E7D32,color:#fff
    style L3 fill:#6A1B9A,color:#fff
    style L4 fill:#BF360C,color:#fff
```

---

</details>

## 🛠️ Stack Tecnológica

<details>
<summary>Clique para expandir / recolher esta seção</summary>

Consulte o manifesto do projeto e as instruções de instalação existentes para confirmar versões e dependências opcionais.

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Runtime | See project manifest | Configured version | Execute the application |
| Data | See repository configuration | Configured version | Persist or exchange project data |

</details>


---

<div align="center">

---

### 🏦 Banco COBOL S/A

*Desenvolvido com rigor técnico, precisão financeira e respeito ao legado*

[![GnuCOBOL](https://img.shields.io/badge/Powered%20by-GnuCOBOL-005CA5?style=flat-square&logo=gnu&logoColor=white)](https://gnucobol.sourceforge.io/)
[![Python](https://img.shields.io/badge/GUI-Python%20tkinter-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![ISAM](https://img.shields.io/badge/Storage-ISAM%20Indexed%20Files-6DB33F?style=flat-square)](https://en.wikipedia.org/wiki/ISAM)
[![Precision](https://img.shields.io/badge/Precision-COMP--3%20Packed%20Decimal-FF6B35?style=flat-square)]()
[![252](https://img.shields.io/badge/Investment-252%20dias%20úteis%20ANBIMA-8B5CF6?style=flat-square)]()

<br/>

```
"The reports of COBOL's death have been greatly exaggerated."
— Toda empresa Fortune 500 que ainda processa trilhões de dólares em COBOL.
```

</div>
## 🎨 Padrões de Projeto Aplicados

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

| Padrão | Módulo | Implementação |
|--------|--------|---------------|
| 🏛️ **Service Orchestrator** | BANKMAIN | Roteia CALL dinâmico para módulos via EVALUATE sobre opção do menu |
| 🗄️ **Repository Pattern** | BANKACCT | Encapsula toda I/O de contas em paragraphs com nomes semânticos |
| ⚡ **Command Pattern** | BANKTRAN | Cada tipo de transação é um comando independente com validação própria |
| 📦 **Unit of Work** | BANKTRAN/BANKTRF | Agrupa débito + crédito + audit record como unidade lógica de operação |
| 🎯 **Strategy Pattern** | BANKINV | Cada produto financeiro tem sua estratégia de cálculo de rentabilidade |
| 📋 **Report Generator** | BANKREP | Separa coleta de dados, processamento e formatação de relatórios |
| 🔌 **Shared Kernel** | BANKDATA.cpy | Copybook com estruturas de dados compartilhadas sem duplicação |
| 🏭 **Facade** | BANKMAIN | Interface unificada para todos os subsistemas bancários |

---

</details>

## 📁 Estrutura do Projeto

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

```
bank_system/
│
├── 📋 COBOL Sources (Módulos de Negócio)
│   ├── BANKMAIN.cob          # Orquestrador principal (entry point)
│   ├── BANKACCT.cob          # Gestão de contas bancárias
│   ├── BANKTRAN.cob          # Processamento de transações
│   ├── BANKTRF.cob           # Transferências avançadas (TED/DOC/PIX multi-chave)
│   ├── BANKPAY.cob           # Pagamentos, boletos e emissão (Módulo 10)
│   ├── BANKINV.cob           # Investimentos e simulações financeiras
│   ├── BANKCRM.cob           # Gestão de clientes (CRM)
│   ├── BANKQRY.cob           # Consultas e extratos (read-only)
│   ├── BANKREP.cob           # Relatórios gerenciais e regulatórios
│   ├── BANKADM.cob           # Módulo administrativo
│   ├── BANKLOAN.cob          # Empréstimos e financiamentos (fórmula PMT, 4 tipos)
│   ├── BANKCARD.cob          # Cartões (débito/crédito, virtual, parcelamentos)
│   ├── BANKSCHD.cob          # Agendamentos de pagamentos/transferências (recorrência)
│   ├── BANKAUTH.cob          # Autenticação, 2FA, PIN, gamificação
│   ├── BANKHELP.cob          # Central de ajuda, FAQ, termos, privacidade
│   ├── BANKFX.cob            # Câmbio e conversão de moedas
│   ├── BANKSEG.cob           # Seguros (vida, residencial, auto, viagem)
│   ├── BANKCONS.cob          # Consórcio (veículos/imóveis/serviços)
│   ├── BANKPREV.cob          # Previdência privada (PGBL/VGBL)
│   ├── BANKDEB.cob           # Cadastro de débito automático
│   ├── BANKCAP.cob           # Títulos de capitalização
│   ├── BANKLIM.cob           # Gestão de limites de crédito
│   ├── BANKNOTIF.cob         # Central de notificações e alertas
│   ├── BANKTAX.cob           # Informe de Rendimentos (IR) anual
│   ├── BANKCHQ.cob           # Gestão de talão de cheques
│   ├── BANKFGTS.cob          # Consulta FGTS e simulação de saque
│   ├── BANKCOB.cob           # Cobrança bancária registrada
│   ├── BANKOVD.cob           # Cheque especial / crédito rotativo
│   ├── BANKPOUP.cob          # Caixinhas/cofrinhos (metas de poupança)
│   ├── BANKCONSIG.cob        # Crédito consignado
│   ├── BANKSCORE.cob         # Motor de score de crédito (0–1000)
│   ├── BANKCASHBACK.cob      # Cashback e programa de fidelidade
│   ├── BANKRENEG.cob         # Renegociação de dívidas
│   ├── BANKPORT.cob          # Portabilidade (salário/crédito/conta)
│   ├── BANKPJ.cob            # Conta digital PJ/MEI
│   └── BANKDOA.cob           # Doações e contribuições sociais
│
├── 📎 COBOL Copybooks
│   └── BANKDATA.cpy          # Estruturas de dados compartilhadas (todos os módulos)
│
├── 💾 Data Files (ISAM/Sequential)
│   ├── BANKACCT.DAT          # Arquivo de contas (indexed)
│   ├── BANKTRAN.DAT          # Arquivo de transações (indexed)
│   ├── BANKCUST.DAT          # Arquivo de clientes (indexed)
│   ├── BANKEMPREST.DAT       # Arquivo de empréstimos (indexed)
│   ├── BANKCART.DAT          # Arquivo de cartões (indexed)
│   ├── BANKAGEND.DAT         # Arquivo de agendamentos (indexed)
│   ├── BANKBOL.DAT           # Arquivo de boletos emitidos (indexed)
│   ├── BANKAUDT.LOG          # Trilha de auditoria (sequential append)
│   ├── BANKREP.TXT           # Relatórios gerados (sequential extend)
│   └── BANKFX/SEG/CONS/PREV/DEB/CAP/LIM/NOTIF/TAX/CHQ/FGTS/
│       COB/OVD/POUP/CONSIG/SCORE/CASHBACK/RENEG/PORT/PJ/DOA.DAT
│       # um arquivo indexado por módulo novo (schema isolado, chave própria)
│
├── 🐍 Python Frontend
│   ├── bank_gui.py               # Interface gráfica tkinter (tema, dashboard, gamificação)
│   ├── bank_export.py            # Motor de exportação multi-formato
│   ├── acceptance_regression.py  # Testes E2E automatizados via pty
│   └── finance_regression.py     # Testes de regressão financeira
│
├── 🔨 Build
│   └── Makefile              # Compilação GnuCOBOL com flags de hardening
│
└── 📦 Binaries (gerados pelo make)
    └── bin/
        ├── bankmain          # Executável principal
        ├── BANKACCT.so  BANKTRAN.so  BANKTRF.so  BANKPAY.so
        ├── BANKINV.so   BANKCRM.so   BANKQRY.so  BANKREP.so
        ├── BANKADM.so   BANKLOAN.so  BANKCARD.so BANKSCHD.so
        ├── BANKAUTH.so  BANKHELP.so  BANKFX.so   BANKSEG.so
        ├── BANKCONS.so  BANKPREV.so  BANKDEB.so  BANKCAP.so
        ├── BANKLIM.so   BANKNOTIF.so BANKTAX.so  BANKCHQ.so
        ├── BANKFGTS.so  BANKCOB.so   BANKOVD.so  BANKPOUP.so
        ├── BANKCONSIG.so BANKSCORE.so BANKCASHBACK.so BANKRENEG.so
        ├── BANKPORT.so  BANKPJ.so    BANKDOA.so
        └── (36 shared objects no total)
```

---

</details>

## 📦 Módulos do Sistema

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### 🏛️ BANKMAIN — Orquestrador Principal

**Papel:** Ponto de entrada da aplicação. Gerencia sessão, controla o arquivo de log e roteia chamadas CALL dinâmicas para os módulos especializados.

**Responsabilidades:**
- Inicialização de sessão com ID baseado em timestamp
- Abertura e controle do arquivo de auditoria (`BANKAUDT.LOG` em modo EXTEND)
- Menu principal cobrindo todo o alfabeto (1–9, A–Z exceto H, mais 0/H)
- Registro de cada operação no log de auditoria com data, hora, opção e código de retorno
- Contadores de sessão: operações realizadas e erros encontrados
- Exibição de sumário de sessão no encerramento

```
╔══════════════════════════════════════════════════╗
║         SISTEMA BANCARIO COBOL v3.0.0            ║
║         Sessao: [ID timestamp]                   ║
╠══════════════════════════════════════════════════╣
║  1. Gestao de Contas        M. Notificacoes      ║
║  2. Transacoes              N. Informe de IR     ║
║  3. Consultas e Extratos    O. Talao de Cheques  ║
║  4. Transferencias          P. FGTS              ║
║  5. Pagamentos              Q. Cobranca Bancaria ║
║  6. Investimentos           R. Cheque Especial   ║
║  7. Gestao de Clientes      S. Caixinhas         ║
║  8. Relatorios              T. Credito Consignado║
║  9. Administracao           U. Score de Credito  ║
║  A. Emprestimos/Financ.     V. Cashback/Fidelid. ║
║  B. Cartoes Bancarios       W. Renegociacao Div. ║
║  C. Agendamentos            X. Portabilidade     ║
║  D. Seguranca e Autenticacao Y. Conta PJ/MEI     ║
║  E. Cambio e Moedas         Z. Doacoes           ║
║  F. Seguros                 H. Ajuda e Suporte   ║
║  G. Consorcio               0. Sair              ║
║  I. Previdencia Privada (PGBL/VGBL)              ║
║  J. Debito Automatico                            ║
║  K. Titulo de Capitalizacao                      ║
║  L. Gestao de Limites de Credito                 ║
╚══════════════════════════════════════╝
```

---

### 🏦 BANKACCT — Gestão de Contas

**Papel:** Repository Pattern completo para o ciclo de vida de contas bancárias.

| Operação | Código | Descrição |
|----------|--------|-----------|
| Abrir Nova Conta | `01` | Coleta dados, valida CPF (algoritmo completo com 2 dígitos), gera número único, grava registro |
| Consultar Conta | `02` | Busca por número via chave primária, exibe dados completos com saldo formatado |
| Atualizar Dados | `03` | Atualiza email/telefone com timestamp de atualização automático |
| Bloquear/Desbloquear | `04` | Toggle de status A↔B — REWRITE somente quando há mudança efetiva |
| Encerrar Conta | `05` | Encerra conta se saldo = zero; marca status `'E'` permanentemente |
| Listar Contas | `06` | Full scan com total de contas e saldo global (usa contador próprio) |
| Buscar por CPF | `07` | Acesso via chave alternativa indexada |
| Aplicar Tarifas | `08` | Tarifa de manutenção para CC ativas — verifica limite antes de debitar |
| Relatório de Contas | `09` | Delega ao módulo BANKREP |
| Voltar | `00` | Fecha arquivo e retorna ao BANKMAIN |

**Geração de número de conta:** `DATA_ATUAL (YYYYMMDD) × 100 + CTR_SESSAO`
**Dígito verificador:** `MOD(numero_conta, 10)`

---

### 💸 BANKTRAN — Processamento de Transações

**Papel:** Command Pattern + Unit of Work. Módulo central de movimentação financeira com trilha de auditoria completa e IDs únicos por sessão.

| Operação | Código | Validações | Audit |
|----------|--------|-----------|-------|
| Depósito | `01` | Valor > 0, conta ativa | ✅ Tipo `DEP` |
| Saque | `02` | Saldo + limite suficiente, limite diário R$ 5.000, valor > 0 | ✅ Tipo `SAQ` |
| TED | `03` | Saldo+limite ≥ valor+taxa, destino ativo, confirmação | ✅ Tipo `TED` |
| DOC | `04` | Mesmas do TED com taxa própria R$ 5,80 | ✅ Tipo `DOC` |
| PIX | `05` | Origem ativa, saldo disponível, limite noturno, destino ativo, taxa zero | ✅ Tipo `PIX` |
| Pagamento Boleto | `06` | Saldo + limite suficiente, valor > 0 | ✅ Tipo `PAG` |
| Consultar Saldo | `07` | Conta ativa | — |
| Extrato 30 dias | `08` | Filtro real por data via `INTEGER-OF-DATE / DATE-OF-INTEGER` | — |
| Estornar Transação | `09` | Somente status `'E'`, chave correta `REG-TRANS-ID`, reversão por tipo | ✅ Status `'X'` |

**ID de Transação:** `YYYYMMDDHHMMSS × 10 + incremento_sessao` — elimina colisão entre sessões.

---

### ↔️ BANKTRF — Módulo de Transferências

**Papel:** Implementação alternativa e mais completa de transferências com suporte a busca PIX por múltiplas chaves.

| Tipo | Taxa | Busca de Destino |
|------|------|-----------------|
| TED | R$ 14,90 | Por número de conta |
| DOC | R$ 5,80 | Por número de conta |
| PIX | R$ 0,00 | Full-scan por CPF (`'C'`), Email (`'E'`) ou Telefone (`'T'`) |

**PIX com múltiplas chaves:** o módulo percorre todos os registros do arquivo de contas comparando o campo informado — mais completo que o PIX de BANKTRAN (que usa somente chave alternativa CPF via índice).

---

### 💳 BANKPAY — Módulo de Pagamentos

**Papel:** Pagamento de boletos bancários com validação rigorosa do dígito verificador por Módulo 10.

**Algoritmo de Validação (Módulo 10):**
1. Extrai exatamente 44 dígitos numéricos do código de barras
2. Percorre posições 43→1 com pesos 2–9 em ciclo crescente
3. Calcula: `DV = 11 - MOD(soma, 11)` — se resultado > 9, DV = 1
4. Compara DV calculado com dígito na posição 44
5. Rejeita o boleto antes de qualquer operação financeira se DV inválido

**Sequência de operação:**
```
Conta → Código de barras → Validar DV → Valor
→ Verificar saldo → Debitar → WRITE audit PAG → Confirmar
```

---

### 📈 BANKINV — Módulo de Investimentos

**Papel:** Strategy Pattern para produtos financeiros com simulador e cálculo real de rentabilidade e IR.

#### Produtos Disponíveis

| Produto | Taxa | Mínimo | IR | Liquidez |
|---------|------|--------|-----|---------|
| 🏆 **CDB** | 105% CDI | R$ 1.000 | Regressivo | No vencimento |
| 🏠 **LCI** | 95% CDI | R$ 5.000 | **Isento** | 90 dias |
| 🌾 **LCA** | 93% CDI | — | **Isento** | 90 dias |
| 🇧🇷 **Tesouro Selic** | 100% SELIC | R$ 30 | Regressivo | D+1 |
| 🇧🇷 **Tesouro IPCA+** | IPCA + spread | R$ 30 | Regressivo | No vencimento |
| 🇧🇷 **Tesouro Prefixado** | 11,87% a.a. | R$ 30 | Regressivo | No vencimento |
| 📊 **Fundo RF DI** | Varia | — | Regressivo | D+1 |
| 📊 **Fundo Multimercado** | Varia | — | Regressivo | D+1 a D+30 |
| 📊 **Fundo Ações** | Varia | — | 15% fixo | D+3 |

#### Tabela de IR Regressivo

| Prazo | Alíquota IR |
|-------|-------------|
| ≤ 180 dias | 🔴 22,5% |
| 181 – 360 dias | 🟠 20,0% |
| 361 – 720 dias | 🟡 17,5% |
| > 720 dias | 🟢 15,0% |

#### Fórmula de Cálculo CDB — Padrão ANBIMA (252 dias úteis)

```
taxa_anual  = CDI × percentual_CDI / 100 / 100
taxa_diaria = EXP(LOG(1 + taxa_anual) / 252)  - 1
valor_bruto = aporte × (1 + taxa_diaria) ^ prazo_dias
rendimento  = valor_bruto - aporte
imposto     = rendimento × aliquota_IR
valor_liq   = valor_bruto - imposto
```

#### Taxas de Mercado Configuradas

| Índice | Taxa a.a. |
|--------|-----------|
| 📊 CDI | 10,5000% |
| 🏛️ SELIC | 10,5000% |
| 📈 IPCA | 4,6200% |
| 📉 IGPM | 3,8900% |

---

### 👥 BANKCRM — Gestão de Clientes

**Papel:** Cadastro e manutenção do perfil completo de clientes com score de crédito e perfil de risco.

**Dados Cadastrais:**

| Campo | PIC | Descrição |
|-------|-----|-----------|
| ID do Cliente | `9(10)` | Chave primária — informada pelo operador |
| Nome | `X(60)` | Nome completo |
| CPF | `X(14)` | Chave alternativa com formatação |
| RG | `X(15)` | Documento de identidade |
| Data de Nascimento | `9(8)` | Formato AAAAMMDD |
| Sexo | `X(1)` | `M` / `F` / `O` |
| Estado Civil | `X(2)` | Código de 2 caracteres |
| Profissão | `X(40)` | — |
| Renda | `S9(11)V99 COMP-3` | Renda mensal em R$ |
| Perfil de Risco | `X(1)` | `C` / `M` / `A` |
| Endereço | Grupo `X(190)` | Logradouro, número, complemento, bairro, cidade, UF, CEP |
| Status | `X(1)` | `A`=Ativo `I`=Inativo `B`=Bloqueado |
| Score de Crédito | `9(4)` | 0–1000 pontos (inicial: 500) |

**Perfis de Risco:**

| Código | Perfil | Característica |
|--------|--------|---------------|
| 🟢 `C` | Conservador | Preferência por renda fixa, baixa volatilidade |
| 🟡 `M` | Moderado | Mix entre renda fixa e variável |
| 🔴 `A` | Arrojado | Aceita alta volatilidade, busca retorno máximo |

---

### 🔍 BANKQRY — Consultas e Extratos

**Papel:** Interface read-only (`OPEN INPUT`) para consultas sem risco de modificação de dados.

| Operação | Código | Chave de Busca | Filtro |
|----------|--------|----------------|--------|
| Consultar por número | `01` | Chave primária (PIC 9(10)) | — |
| Consultar por CPF | `02` | Chave alternativa indexada (PIC X(11)) | — |
| Extrato rápido 30 dias | `03` | Número da conta (full-scan transações) | `DATA >= (HOJE - 30)` |

**Filtro temporal:** `INTEGER-OF-DATE(HOJE) - 30 → DATE-OF-INTEGER(resultado)` — respeita meses com 28/29/30/31 dias corretamente.

---

### 📊 BANKREP — Relatórios

**Papel:** Report Generator Pattern. Gera relatórios persistidos em `BANKREP.TXT` com `OPEN EXTEND` — sem destruir conteúdo anterior.

| Relatório | Código | Conteúdo |
|-----------|--------|---------|
| Balancete Geral | `01` | Todas as contas com saldos; totais CC/CP; ativas/bloqueadas |
| Resumo por Tipo | `02` | Contagem de contas por categoria |
| Movimentação Diária | `03` | Total DEP/SAQ/TRF do dia atual com filtro por `DATA_TRANS = HOJE` |
| Saldos Negativos | `04` | Contas com `saldo < 0` (overdraft) |
| Top 10 Saldos | `05` | Estrutura para algoritmo de ordenação |
| Inadimplência | `06` | Contas com limite utilizado > 80% |
| DRE Simplificado | `07` | Receitas de tarifas e juros vs despesas operacionais |
| Relatório BCB | `08` | Formato SCR — Sistema de Informações de Crédito do Banco Central |

---

### ⚙️ BANKADM — Administração

**Papel:** Operações administrativas e de manutenção do sistema.

| Operação | Código | Descrição |
|----------|--------|-----------|
| Estatísticas Gerais | `01` | Contagem total de registros em CONTAS, TRANS e CLIENTES via full-scan |
| Voltar | `00` | Retorna ao menu anterior |

O menu administrativo não permite apagar o log. Mantenha os registros de auditoria em modo append-only e arquive-os fora da aplicação com acesso de escrita restrito.

---

### 💰 BANKLOAN — Empréstimos e Financiamentos

**Papel:** Ciclo completo de crédito — simulação, contratação, pagamento de parcelas e quitação antecipada.

| Operação | Código | Descrição |
|----------|--------|-----------|
| Solicitar | `01` | Seleção de tipo → taxa → fórmula PMT → crédito na conta |
| Consultar | `02` | Busca por ID do empréstimo |
| Pagar Parcela | `03` | Valida status `'A'`, desconta PMT, atualiza saldo, marca `'Q'` ao quitar |
| Simular | `04` | Exibe total + juros sem gravar arquivos |
| Listar por Conta | `05` | Scan sequencial filtrado por conta |
| Quitar Antecipado | `06` | Paga saldo devedor total de uma vez |

**Tipos de empréstimo:** Pessoal 1,99%/mês · Consignado 1,49%/mês · Imobiliário 0,79%/mês · Veículo 1,69%/mês

**Fórmula PMT:** `PMT = PV × i×(1+i)^n / ((1+i)^n − 1)` calculada iterativamente.

---

### 💳 BANKCARD — Gestão de Cartões

**Papel:** Ciclo completo de cartões — emissão, compras, faturas, cartão virtual e parcelamentos.

| Operação | Código | Descrição |
|----------|--------|-----------|
| Emitir | `01` | Cria cartão débito ou crédito (16 dígitos, bandeira VISA/MASTER) |
| Consultar | `02` | Dados completos e limite disponível |
| Bloquear/Desbloquear | `03`/`04` | Alterna status `'A'`↔`'B'` |
| Alterar Limite | `05` | Modifica limite de crédito |
| Fatura | `06` | Fatura atual com itens |
| Pagar Fatura | `07` | Total ou parcial |
| Cartão Virtual | `A` | Número determinístico da conta (prefixo `4567...`), CVV fixo, validade 12/2030 |
| Compra Débito | `B` | Debita direto no saldo da conta |
| Compra Crédito | `C` | Debita do limite disponível, soma à fatura |
| Compra Parcelada | `D` | 2–24 parcelas; bloqueia limite total, lança 1ª parcela na fatura |

---

### 📅 BANKSCHD — Agendamentos

**Papel:** Transferências e pagamentos agendados com suporte a recorrência.

| Operação | Código | Descrição |
|----------|--------|-----------|
| Agendar Transferência | `01` | TED/DOC/PIX com data futura e recorrência |
| Agendar Pagamento | `02` | Tipo BOL com descrição |
| Listar Agendados | `03` | Todos os itens pendentes/processados da conta |
| Cancelar | `04` | Apenas se status `'P'` (pendente) |
| Processar Vencidos | `05` | Scan completo — executa todos com `DT_AGEND ≤ HOJE` |

**Recorrência:** `U`=único / `M`=mensal (+30 dias) / `S`=semanal (+7 dias)

---

### 🔐 BANKAUTH — Autenticação e 2FA

**Papel:** Login com CPF+senha, bloqueio por tentativas, 2FA, troca de PIN e recompensas de gamificação.

| Operação | Código | Descrição |
|----------|--------|-----------|
| Login | `01` | CPF + senha, máx 3 tentativas, verificação de status da conta |
| Alterar Senha | `02` | Atual + nova + confirmação, valida igualdade, REWRITE no registro |
| 2FA | `03` | Código de 6 dígitos baseado em horário (HHMMSS MOD 899999 + 100000) |
| Recuperar Acesso | `04` | Exibe e-mail cadastrado, orienta contato com admin |
| Pontos e Badges | `05` | Níveis BRONZE / PRATA / OURO / PLATINA |

**Gamificação:** BRONZE (0–999 pts) → PRATA (1.000) → OURO (5.000) → PLATINA (10.000+)

---

### ❓ BANKHELP — Central de Ajuda

**Papel:** Documentação interna — sem dependências externas.

| Tópico | Código | Conteúdo |
|--------|--------|---------|
| FAQ | `01` | 8 perguntas/respostas sobre contas, transferências, cartões, boletos, exportação, senhas |
| Guia Rápido | `02` | Navegação por todos os 15 módulos |
| Termos de Uso | `03` | Políticas, usos proibidos, responsabilidade |
| Política de Privacidade | `04` | Dados coletados, LGPD, direitos do titular |
| Fale Conosco | `05` | 0800, SAC 24h, Ouvidoria, e-mail, endereço |
| Sobre | `06` | Versão, 15 módulos listados, arquivos de dados, arquitetura |

---

### 📤 bank_export — Exportação Multi-Formato

**Papel:** Motor Python puro que analisa a saída stdout do COBOL e exporta em múltiplos formatos.

| Formato | Biblioteca | Recursos |
|---------|-----------|---------|
| CSV | stdlib | Headers, separador ponto-e-vírgula |
| TXT | stdlib | Saída COBOL bruta verbatim |
| JSON | stdlib | Array de objetos de transação |
| XML | stdlib | Raiz `<transactions>` com filhos `<transaction>` |
| HTML | stdlib | Tabela CSS responsiva com branding bancário |
| Markdown | stdlib | Formato de tabela GFM |
| Excel (.xlsx) | openpyxl | Cabeçalho estilizado, freeze panes, auto-largura, aba Info |
| PDF | fpdf2 | A4 paisagem, linhas zebradas, rodapé com número de página |

```bash
make export-deps   # pip install openpyxl fpdf2
```

---

</details>

## 💼 Regras de Negócio

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### 🏦 Contas Bancárias

#### Tipos de Conta

| Código | Nome | Limite de Crédito | Tarifa Manutenção |
|--------|------|-------------------|-------------------|
| `CC` | Conta Corrente | R$ 500,00 (negativo) | R$ 12,90/mês |
| `CP` | Conta Poupança | Sem limite | Isenta |
| `CS` | Conta Salário | Sem limite | Isenta |
| `CI` | Conta Investimento | Sem limite | Isenta |

#### Ciclo de Vida da Conta

```mermaid
stateDiagram-v2
    [*] --> Pendente : Abertura iniciada
    Pendente --> Ativa : Documentação aprovada
    Ativa --> Bloqueada : Bloqueio manual\nou suspeita de fraude
    Bloqueada --> Ativa : Desbloqueio manual\npelo operador
    Ativa --> Encerrada : Saldo = 0\n+ solicitação formal
    Bloqueada --> Encerrada : Encerramento\nforçado
    Encerrada --> [*] : Estado final\nsem reativação

    note right of Ativa : Código 'A'\nTodas as operações liberadas
    note right of Bloqueada : Código 'B'\nSomente consultas
    note right of Encerrada : Código 'E'\nPermanente — sem reativação
    note left of Pendente : Código 'P'\nAguardando aprovação
```

#### Regras de Negócio — Contas

- ✅ CPF validado pelo **algoritmo completo** (dois dígitos verificadores + rejeição de 10 sequências inválidas)
- ✅ Alerta emitido quando CPF já possui conta cadastrada (múltiplas contas permitidas por CPF)
- ✅ Número de conta gerado como `YYYYMMDD × 100 + sequencial_sessão`
- ✅ Dígito verificador calculado como `MOD(numero_conta, 10)`
- ✅ Tarifa de manutenção somente debitada quando `(saldo - tarifa) ≥ limite` — não viola o limite contratual
- ✅ Encerramento bloqueado quando `saldo ≠ 0` (positivo ou negativo)
- ✅ Bloqueio/Desbloqueio: REWRITE executado apenas quando o status efetivamente muda

---

### 💸 Transações e Limites

#### Limites Operacionais

| Operação | Limite | Condição |
|----------|--------|---------|
| 💵 Saque diário | R$ 5.000,00 | Por conta, por dia |
| 🔄 Transferência diária | R$ 10.000,00 | TED/DOC |
| ⚡ PIX diário | R$ 20.000,00 | Horário comercial |
| 🌙 PIX noturno | R$ 1.000,00 | 22h00 – 06h00 |

#### Taxas por Operação

| Operação | Taxa | Observação |
|----------|------|------------|
| Depósito | Gratuito | — |
| Saque | Gratuito | Limite diário aplicável |
| TED | R$ 14,90 | Verificada junto com o saldo disponível |
| DOC | R$ 5,80 | Verificada junto com o saldo disponível |
| PIX | **R$ 0,00** | Taxa zero garantida em qualquer horário |
| Boleto | Gratuito | Validação Módulo 10 obrigatória |
| Tarifa CC | R$ 12,90/mês | Somente conta corrente ativa |

#### Cálculo de Saldo Disponível

```
saldo_disponivel = saldo_atual + abs(limite_conta)

Exemplo — conta corrente com limite R$ 500:
  Saldo  R$ 100,00  →  disponível  R$ 600,00
  Saldo  R$   0,00  →  disponível  R$ 500,00
  Saldo  R$ -200,00 →  disponível  R$ 300,00
  Saldo  R$ -500,00 →  disponível  R$   0,00  ← limite esgotado
```

#### Status de Transação

| Código | Significado |
|--------|-------------|
| `P` | Pendente — aguardando processamento |
| `E` | Efetivada — processada com sucesso |
| `C` | Cancelada — cancelada antes da execução |
| `X` | Estornada — revertida após efetivação |

---

### 📊 Validação de CPF

```mermaid
flowchart TD
    A["📥 CPF Informado (11 dígitos)"] --> B{Sequência\ninválida?\n000...9\n111...9...}
    B -->|"Sim"| FAIL["❌ CPF INVÁLIDO"]
    B -->|"Não"| C["Calcular 1º DV\n∑(dígito[i] × (11-i)) para i = 1..9"]
    C --> D["resto = MOD(soma, 11)"]
    D --> E{resto < 2?}
    E -->|"Sim"| F["DV₁ = 0"]
    E -->|"Não"| G["DV₁ = 11 - resto"]
    F --> H{DV₁ = CPF[10]?}
    G --> H
    H -->|"Não"| FAIL
    H -->|"Sim"| I["Calcular 2º DV\n∑(dígito[i] × (12-i)) para i = 1..10"]
    I --> J["resto = MOD(soma, 11)"]
    J --> K{resto < 2?}
    K -->|"Sim"| L["DV₂ = 0"]
    K -->|"Não"| M["DV₂ = 11 - resto"]
    L --> N{DV₂ = CPF[11]?}
    M --> N
    N -->|"Não"| FAIL
    N -->|"Sim"| OK["✅ CPF VÁLIDO"]

    style FAIL fill:#c62828,color:#fff
    style OK fill:#2e7d32,color:#fff
    style A fill:#1565c0,color:#fff
```

---

</details>

## ✅ Requisitos Funcionais

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

<details>
<summary><strong>🏦 RF01–RF10 — Gestão de Contas</strong></summary>

| ID | Requisito |
|----|-----------|
| RF01 | O sistema deve permitir abertura de conta com coleta de: nome, CPF, tipo, agência, email e telefone |
| RF02 | O sistema deve validar o CPF pelo algoritmo oficial (dois dígitos verificadores) antes de criar a conta |
| RF03 | O sistema deve rejeitar CPFs com todos os dígitos iguais (000...0 a 999...9) |
| RF04 | O sistema deve gerar número de conta único por sessão com base em data e sequencial |
| RF05 | O sistema deve calcular dígito verificador da conta automaticamente |
| RF06 | O sistema deve exibir confirmação de abertura somente quando o WRITE for bem-sucedido (FS=00) |
| RF07 | O sistema deve suportar quatro tipos de conta: CC, CP, CS e CI |
| RF08 | O sistema deve permitir bloqueio e desbloqueio de conta (status A↔B) realizando REWRITE apenas quando há mudança efetiva |
| RF09 | O sistema deve impedir encerramento de conta com saldo diferente de zero |
| RF10 | O sistema deve aplicar tarifa de manutenção somente quando o saldo não ultrapassar o limite após o débito |

</details>

<details>
<summary><strong>💸 RF11–RF28 — Transações</strong></summary>

| ID | Requisito |
|----|-----------|
| RF11 | O sistema deve aceitar depósitos em qualquer conta ativa, valor positivo obrigatório |
| RF12 | O sistema deve validar saldo disponível (saldo + limite) antes de qualquer débito |
| RF13 | O sistema deve aplicar limite diário de R$ 5.000 para saques |
| RF14 | O sistema deve cobrar taxa de R$ 14,90 para TED e deduzir do saldo do remetente |
| RF15 | O sistema deve cobrar taxa de R$ 5,80 para DOC e deduzir do saldo do remetente |
| RF16 | O sistema deve executar PIX sem taxa (R$ 0,00) em qualquer horário |
| RF17 | O sistema deve limitar PIX a R$ 1.000 entre 22h00 e 06h00 |
| RF18 | O sistema deve solicitar conta de origem antes de qualquer operação PIX |
| RF19 | O sistema deve verificar se a conta de destino está ativa antes de transferências e PIX |
| RF20 | O sistema deve registrar todas as transações bem-sucedidas no arquivo BANKTRAN.DAT com tipo correto |
| RF21 | O sistema deve gerar IDs de transação baseados em timestamp (YYYYMMDDHHMMSS×10) para evitar colisão entre sessões |
| RF22 | O sistema deve exibir alerta quando o WRITE do registro de auditoria falhar, sem reverter a operação |
| RF23 | O sistema deve exibir extrato com filtro real dos últimos 30 dias usando cálculo por inteiro de data |
| RF24 | O sistema deve permitir estorno somente de transações com status 'E' (Efetivada) |
| RF25 | O sistema deve usar `REG-TRANS-ID` (chave do arquivo) no READ do estorno, não uma variável de working-storage |
| RF26 | O sistema deve usar `REG-CONTA-NUM` (chave do arquivo) no READ de reversão de estorno |
| RF27 | O sistema deve validar código de barras pelo algoritmo Módulo 10 antes de pagar boleto |
| RF28 | O sistema deve registrar pagamento de boleto com tipo 'PAG' no arquivo de transações |

</details>

<details>
<summary><strong>📈 RF29–RF36 — Investimentos</strong></summary>

| ID | Requisito |
|----|-----------|
| RF29 | O sistema deve calcular rentabilidade diária de CDB usando `EXP(LOG(1+r)/252)` — base 252 dias úteis ANBIMA |
| RF30 | O sistema deve aplicar IR regressivo: 22,5% (≤180d), 20% (≤360d), 17,5% (≤720d), 15% (>720d) |
| RF31 | O sistema deve informar que LCI e LCA são isentos de IR |
| RF32 | O sistema deve impor valor mínimo de R$ 1.000 para CDB e R$ 5.000 para LCI |
| RF33 | O sistema deve exibir valor bruto, IR e valor líquido antes de confirmar a aplicação |
| RF34 | O sistema deve oferecer simulador de investimento com os mesmos cálculos do CDB |
| RF35 | O sistema deve exibir as taxas de mercado atuais (CDI, SELIC, IPCA, IGPM) no menu de investimentos |
| RF36 | O sistema deve oferecer pelo menos 5 tipos de produtos: CDB, LCI, LCA, Tesouro, Fundos |

</details>

<details>
<summary><strong>👥 RF37–RF41 — Clientes (CRM)</strong></summary>

| ID | Requisito |
|----|-----------|
| RF37 | O sistema deve cadastrar cliente com dados pessoais, financeiros e de endereço completos |
| RF38 | O sistema deve suportar três perfis de risco: Conservador (C), Moderado (M) e Arrojado (A) |
| RF39 | O sistema deve atribuir score de crédito inicial de 500 pontos a novos clientes |
| RF40 | O sistema deve suportar os status de cliente: Ativo (A), Inativo (I) e Bloqueado (B) |
| RF41 | O sistema deve permitir busca de cliente por ID (chave primária) e por CPF (chave alternativa) |

</details>

<details>
<summary><strong>📊 RF42–RF48 — Relatórios e Administração</strong></summary>

| ID | Requisito |
|----|-----------|
| RF42 | O sistema deve gerar balancete com totais por tipo de conta (CC, CP) e status |
| RF43 | O sistema deve persistir relatórios em BANKREP.TXT sem apagar conteúdo anterior (OPEN EXTEND com fallback) |
| RF44 | O sistema deve calcular movimentação diária filtrando por data atual |
| RF45 | O sistema deve listar contas com saldo negativo (overdraft) |
| RF46 | O sistema deve registrar cada operação do menu principal no log de auditoria com timestamp |
| RF47 | O sistema deve exibir sumário de sessão ao encerrar: total de operações e erros |
| RF48 | O sistema deve exibir estatísticas gerais (contagem de contas, transações e clientes) no módulo de administração |

</details>

---

</details>

## ⚡ Requisitos Não Funcionais

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

| Categoria | ID | Requisito |
|-----------|----|-----------|
| 🎯 **Precisão** | RNF01 | Todos os cálculos financeiros usam `COMP-3` (packed decimal BCD) — sem ponto flutuante binário |
| 🎯 **Precisão** | RNF02 | Fórmulas de investimento seguem padrão ANBIMA — base 252 dias úteis por ano |
| 🔐 **Segurança** | RNF03 | CPF validado pelo algoritmo completo (2 dígitos) antes de qualquer abertura de conta |
| 🔐 **Segurança** | RNF04 | Contas bloqueadas ou encerradas não podem realizar transações |
| 🔐 **Segurança** | RNF05 | IDs de transação únicos entre sessões via timestamp `YYYYMMDDHHMMSS × 10` |
| 🔐 **Segurança** | RNF06 | Limite PIX noturno (22h–06h) de R$ 1.000 verificado antes da execução |
| 📋 **Auditoria** | RNF07 | Toda transação financeira bem-sucedida gera registro em BANKTRAN.DAT |
| 📋 **Auditoria** | RNF08 | Falha no WRITE de auditoria deve exibir aviso mas não bloquear a operação |
| 📋 **Auditoria** | RNF09 | Log de sessão em BANKAUDT.LOG aberto em modo EXTEND (append-only por sessão) |
| 🔧 **Modularidade** | RNF10 | Módulos compilados como shared objects (`.so`) carregados via `CALL` dinâmico |
| 🔧 **Modularidade** | RNF11 | Estruturas de dados compartilhadas exclusivamente via copybook `BANKDATA.cpy` |
| ⚡ **Desempenho** | RNF12 | Acesso a contas por número e CPF usa índices ISAM — sem full-scan |
| ⚡ **Desempenho** | RNF13 | Extratos e relatórios usam full-scan com filtro por data aplicado durante a leitura |
| 🖥️ **Interface** | RNF14 | GUI sincroniza stdout do processo COBOL via fila thread-safe (`queue.Queue`) |
| 🖥️ **Interface** | RNF15 | GUI envia sequências de input com delay configurável (padrão 80ms entre inputs) |
| 🧪 **Testabilidade** | RNF16 | Sistema testável via pseudo-terminal (pty) sem qualquer interação humana |
| 🌍 **Localização** | RNF17 | `DECIMAL-POINT IS COMMA` ativo em todos os módulos (padrão pt-BR) |
| 🏗️ **Compilação** | RNF18 | Flags de hardening: `-D_FORTIFY_SOURCE=3 -fsigned-char -ggdb3 -pipe` |
| 🔄 **Compatibilidade** | RNF19 | Código em formato fixo COBOL (colunas 1–72), compatível com GnuCOBOL 3.x |

---

</details>

## 🗄️ Modelo de Dados

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### Diagrama Entidade-Relacionamento

```mermaid
erDiagram
    CONTA {
        PIC9_10   NUM_CONTA       PK  "Número único gerado automaticamente"
        PIC9_4    AGENCIA             "Código da agência (4 dígitos)"
        PIC9_1    DIGITO              "Dígito verificador MOD(num,10)"
        PICX2     TIPO                "CC / CP / CS / CI"
        PICX1     STATUS              "A=Ativa B=Bloqueada E=Encerrada P=Pendente"
        COMP3     SALDO               "S9(13)V99 — saldo atual em R$"
        COMP3     LIMITE              "S9(11)V99 — limite de crédito"
        PICX60    TITULAR             "Nome completo do titular"
        PICX11    CPF             UK  "CPF sem formatação (chave alternativa)"
        PICX80    EMAIL               "Email de contato"
        PICX15    TELEFONE            "Telefone de contato"
        PIC9_8    DT_ABERTURA         "AAAAMMDD — data de abertura"
        PIC9_8    DT_ATUALIZACAO      "Última modificação"
        PICX64    SENHA_HASH          "Hash da senha (campo reservado)"
    }

    TRANSACAO {
        PIC9_15   TRANS_ID        PK  "YYYYMMDDHHMMSS×10+seq — único entre sessões"
        PIC9_10   CONTA_ORG       FK  "Conta de origem"
        PIC9_10   CONTA_DEST      FK  "Conta de destino (0 quando N/A)"
        PICX3     TIPO                "DEP SAQ TED DOC PIX PAG TRF TAR REN"
        COMP3     VALOR               "S9(13)V99 — valor da operação em R$"
        PIC9_8    DATA                "AAAAMMDD"
        PIC9_6    HORA                "HHMMSS"
        PICX100   DESCRICAO           "Descrição livre da operação"
        PICX1     STATUS              "P=Pendente E=Efetivada C=Cancelada X=Estornada"
        PIC9_12   NSU                 "Número Sequencial Único"
        PICX10    CANAL               "AGENCIA INTERNET APP MODTRF MODPAY"
    }

    CLIENTE {
        PIC9_10   CLI_ID          PK  "ID único informado pelo operador"
        PICX60    NOME                "Nome completo"
        PICX14    CPF             UK  "CPF com formatação (chave alternativa)"
        PICX15    RG                  "Documento de identidade"
        PIC9_8    DT_NASC             "Data de nascimento AAAAMMDD"
        PICX1     SEXO                "M=Masculino F=Feminino O=Outro"
        PICX2     ESTADO_CIVIL        "Código 2 caracteres"
        PICX40    PROFISSAO           "Profissão declarada"
        COMP3     RENDA               "S9(11)V99 — renda mensal em R$"
        PICX1     PERFIL_RISCO        "C=Conservador M=Moderado A=Arrojado"
        PICX190   ENDERECO            "Logradouro, número, complemento, bairro, cidade, UF, CEP"
        PICX1     STATUS              "A=Ativo I=Inativo B=Bloqueado"
        PIC9_4    SCORE_CREDITO       "Score de crédito 0–1000 (inicial: 500)"
    }

    CONTA ||--o{ TRANSACAO : "origina (CONTA_ORG)"
    CONTA ||--o{ TRANSACAO : "recebe (CONTA_DEST)"
    CLIENTE ||--o{ CONTA : "é titular de"
```

### Especificação dos Arquivos ISAM

<details>
<summary><strong>📋 BANKACCT.DAT — Arquivo de Contas</strong></summary>

| Propriedade | Valor |
|-------------|-------|
| Organização | `INDEXED` |
| Modo de Acesso | `DYNAMIC` |
| Chave Primária | `REG-CONTA-NUM` — PIC 9(10) |
| Chave Alternativa | `REG-CONTA-CPF` — PIC X(11) — `WITH DUPLICATES` |
| Tamanho do registro | ~279 bytes |
| Arquivo de índice | `BANKACCT.DAT.1` (gerado automaticamente pelo GnuCOBOL) |
| Módulos com acesso `I-O` | BANKACCT, BANKTRAN, BANKTRF, BANKPAY |
| Módulos com acesso `INPUT` | BANKQRY, BANKREP, BANKADM |

</details>

<details>
<summary><strong>📋 BANKTRAN.DAT — Arquivo de Transações</strong></summary>

| Propriedade | Valor |
|-------------|-------|
| Organização | `INDEXED` |
| Modo de Acesso | `DYNAMIC` |
| Chave Primária | `REG-TRANS-ID` — PIC 9(15) |
| Formato do ID | `YYYYMMDDHHMMSS × 10 + incremento_sessão` (0–9) |
| Tamanho do registro | ~169 bytes |
| Módulos com acesso `I-O` | BANKTRAN, BANKTRF, BANKPAY |
| Módulos com acesso `INPUT` | BANKQRY, BANKREP, BANKADM |

</details>

<details>
<summary><strong>📋 BANKCUST.DAT — Arquivo de Clientes</strong></summary>

| Propriedade | Valor |
|-------------|-------|
| Organização | `INDEXED` |
| Modo de Acesso | `DYNAMIC` |
| Chave Primária | `REG-CLI-ID` — PIC 9(10) |
| Chave Alternativa | `REG-CLI-CPF` — PIC X(14) — única |
| Tamanho do registro | ~407 bytes |
| Score inicial | 500 pontos |
| Módulos com acesso `I-O` | BANKCRM |
| Módulos com acesso `INPUT` | BANKADM |

</details>

---

</details>

## 🔄 Fluxos do Sistema

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### Ciclo de Vida da Conta

```mermaid
sequenceDiagram
    autonumber
    actor Operador
    participant BANKMAIN
    participant BANKACCT
    participant ARQCONTAS as BANKACCT.DAT

    Operador->>BANKMAIN: Seleciona "1. Gestao de Contas"
    BANKMAIN->>BANKACCT: CALL 'BANKACCT' USING WS-RETORNO

    Note over BANKACCT: OPEN I-O BANKACCT.DAT

    Operador->>BANKACCT: Seleciona "01. Abrir Nova Conta"
    BANKACCT->>Operador: Solicita dados (nome, CPF, tipo, agência, email, tel)
    Operador->>BANKACCT: Informa os dados

    BANKACCT->>BANKACCT: Valida CPF (2 dígitos + sequências inválidas)

    alt CPF inválido
        BANKACCT->>Operador: "CPF INVALIDO - OPERACAO CANCELADA"
    else CPF válido
        BANKACCT->>ARQCONTAS: READ KEY IS REG-CONTA-CPF (alerta duplicidade)
        BANKACCT->>BANKACCT: Gera número = YYYYMMDD × 100 + CTR_SESSAO
        BANKACCT->>BANKACCT: Calcula DV = MOD(numero, 10)
        BANKACCT->>BANKACCT: Status = 'A', Saldo = 0, Limite = -500 (CC)
        BANKACCT->>ARQCONTAS: WRITE REG-CONTA

        alt WRITE FS=00 (sucesso)
            BANKACCT->>Operador: "CONTA ABERTA COM SUCESSO!" + dados completos
        else WRITE FS=22 (chave duplicada)
            BANKACCT->>Operador: "ERRO AO CRIAR CONTA: 22"
        end
    end

    Operador->>BANKACCT: Seleciona "00. Voltar"
    Note over BANKACCT: CLOSE BANKACCT.DAT
    BANKACCT->>BANKMAIN: GOBACK (LS-CODIGO)
    BANKMAIN->>BANKMAIN: Registra no BANKAUDT.LOG
```

### Fluxo Transações TED/PIX

```mermaid
sequenceDiagram
    autonumber
    actor Cliente
    participant BANKTRAN
    participant ARQCONTAS as BANKACCT.DAT
    participant ARQTRANS as BANKTRAN.DAT

    Note over BANKTRAN: WS-PROXIMO-ID = YYYYMMDDHHMMSS × 10

    Cliente->>BANKTRAN: Seleciona TED (03) ou PIX (05)

    rect rgb(20, 60, 20)
        Note over BANKTRAN,ARQCONTAS: VALIDAÇÃO CONTA ORIGEM
        BANKTRAN->>Cliente: Solicita número da conta origem
        Cliente->>BANKTRAN: Informa conta origem
        BANKTRAN->>ARQCONTAS: READ KEY IS REG-CONTA-NUM
        alt Não encontrada / Inativa
            BANKTRAN->>Cliente: Mensagem de erro
        end
    end

    rect rgb(60, 20, 20)
        Note over BANKTRAN,ARQCONTAS: VALIDAÇÃO CONTA DESTINO
        BANKTRAN->>Cliente: Solicita conta destino (número ou CPF para PIX)
        Cliente->>BANKTRAN: Informa destino
        BANKTRAN->>ARQCONTAS: READ KEY IS REG-CONTA-NUM ou REG-CONTA-CPF
        alt Não encontrada / Inativa
            BANKTRAN->>Cliente: Mensagem de erro
        end
    end

    rect rgb(20, 20, 60)
        Note over BANKTRAN: VALIDAÇÕES FINANCEIRAS
        BANKTRAN->>Cliente: Solicita valor
        Cliente->>BANKTRAN: Informa valor
        BANKTRAN->>BANKTRAN: disponivel = saldo_orig + limite_orig
        BANKTRAN->>BANKTRAN: total = valor + taxa_corrente (PIX: taxa=0)
        alt Saldo insuficiente
            BANKTRAN->>Cliente: "SALDO INSUFICIENTE"
        else PIX entre 22h-06h > R$1.000
            BANKTRAN->>Cliente: "LIMITE PIX NOTURNO"
        end
    end

    rect rgb(60, 40, 0)
        Note over BANKTRAN,ARQTRANS: EXECUÇÃO
        BANKTRAN->>Cliente: "Confirmar? (S/N)" — apenas TED/DOC
        BANKTRAN->>ARQCONTAS: REWRITE origem (saldo - valor - taxa)
        alt Falha no débito
            BANKTRAN->>Cliente: "ERRO AO DEBITAR CONTA ORIGEM"
        else Débito OK
            BANKTRAN->>ARQCONTAS: REWRITE destino (saldo + valor)
            alt Falha no crédito
                BANKTRAN->>Cliente: "ERRO AO CREDITAR CONTA DESTINO"
            else Crédito OK
                BANKTRAN->>BANKTRAN: ADD 1 TO WS-PROXIMO-ID
                BANKTRAN->>ARQTRANS: WRITE REG-TRANS (tipo=TED/DOC/PIX correto)
                BANKTRAN->>Cliente: "TED/DOC/PIX REALIZADO COM SUCESSO!"
            end
        end
    end
```

### Fluxo de Validação de CPF

```mermaid
flowchart LR
    subgraph IN["📥 Entrada"]
        CPF["CPF 11 dígitos\nex: 52998224725"]
    end

    subgraph V1["🔍 Pré-validação"]
        SQ{"Todos dígitos\niguais?\n00000000000\n...99999999999"}
    end

    subgraph V2["🧮 1º Dígito Verificador"]
        D1["∑(dig[i] × (11-i))\ni = 1..9"]
        R1["resto = MOD(soma,11)"]
        C1{"resto < 2?"}
        DV1A["DV₁ = 0"]
        DV1B["DV₁ = 11 - resto"]
        CK1{"DV₁ = CPF[10]?"}
    end

    subgraph V3["🧮 2º Dígito Verificador"]
        D2["∑(dig[i] × (12-i))\ni = 1..10"]
        R2["resto = MOD(soma,11)"]
        C2{"resto < 2?"}
        DV2A["DV₂ = 0"]
        DV2B["DV₂ = 11 - resto"]
        CK2{"DV₂ = CPF[11]?"}
    end

    OK(["✅ VÁLIDO\nCPF aceito"])
    NOK(["❌ INVÁLIDO\nOperação cancelada"])

    CPF --> SQ
    SQ -->|"Sim"| NOK
    SQ -->|"Não"| D1 --> R1 --> C1
    C1 -->|"Sim"| DV1A --> CK1
    C1 -->|"Não"| DV1B --> CK1
    CK1 -->|"Não"| NOK
    CK1 -->|"Sim"| D2 --> R2 --> C2
    C2 -->|"Sim"| DV2A --> CK2
    C2 -->|"Não"| DV2B --> CK2
    CK2 -->|"Não"| NOK
    CK2 -->|"Sim"| OK

    style OK fill:#2e7d32,color:#fff,stroke:#1b5e20
    style NOK fill:#c62828,color:#fff,stroke:#b71c1c
    style IN fill:#1565c0,color:#fff,stroke:#0d47a1
```

### Fluxo de Pagamento de Boleto (Módulo 10)

```mermaid
flowchart TD
    A["📋 Código de Barras\n(até 50 caracteres com formatação)"] --> B["Extrair somente dígitos numéricos"]
    B --> C{"Exatamente\n44 dígitos?"}
    C -->|"Não"| E1["❌ CODIGO INVALIDO\n(44 DIGITOS)"]
    C -->|"Sim"| D["Algoritmo Módulo 10:\nPercorre posições 43→1\ncom pesos 2–9 em ciclo"]
    D --> E["DV_calc = 11 - MOD(soma, 11)\nse DV_calc > 9 → DV_calc = 1"]
    E --> G{"DV_calc =\nCódigo[44]?"}
    G -->|"Não"| E2["❌ REPROVADO NO DV"]
    G -->|"Sim"| H["✅ Código válido\nSolicitar conta e valor"]
    H --> I["Verificar saldo disponível\n(saldo + limite ≥ valor)"]
    I --> J{"Suficiente?"}
    J -->|"Não"| E3["❌ SALDO INSUFICIENTE"]
    J -->|"Sim"| K["REWRITE conta\n(débito do valor)"]
    K --> L["WRITE REG-TRANS\ntipo='PAG', canal='AGENCIA'"]
    L --> M["✅ BOLETO PAGO COM SUCESSO!"]

    style E1 fill:#c62828,color:#fff
    style E2 fill:#c62828,color:#fff
    style E3 fill:#c62828,color:#fff
    style M fill:#2e7d32,color:#fff
    style H fill:#1565c0,color:#fff
```

### Fluxo de Investimento CDB

```mermaid
flowchart TD
    A["📈 Módulo de Investimentos"] --> B["Exibe taxas de mercado\nCDI: 10,5% / SELIC: 10,5%\nIPCA: 4,62% / IGPM: 3,89%"]
    B --> C["Seleciona CDB (01)"]
    C --> D{"Valor ≥\nR$ 1.000?"}
    D -->|"Não"| E["❌ VALOR ABAIXO DO MINIMO"]
    D -->|"Sim"| F["Informa prazo em dias"]
    F --> G["Calcula taxa anual:\ntaxa = CDI × 105% / 100 / 100"]
    G --> H["Calcula taxa diária:\ntaxa_d = EXP(LOG(1+taxa)/252) - 1"]
    H --> I["Calcula valor bruto:\nbruto = aporte × (1+taxa_d)^prazo"]
    I --> J{"Prazo (dias)?"}
    J -->|"≤ 180"| K["IR = 22,5%"]
    J -->|"≤ 360"| L["IR = 20,0%"]
    J -->|"≤ 720"| M["IR = 17,5%"]
    J -->|"> 720"| N["IR = 15,0%"]
    K & L & M & N --> O["imposto = (bruto - aporte) × IR\nlíquido = bruto - imposto"]
    O --> P["Exibe simulação:\n• Aplicação: R$ X\n• Valor bruto: R$ Y\n• IR (xx%): R$ Z\n• Valor líquido: R$ W"]
    P --> Q{"Confirmar\nS/N?"}
    Q -->|"N"| R["OPERACAO CANCELADA"]
    Q -->|"S"| S["✅ APLICACAO REALIZADA!"]

    style E fill:#c62828,color:#fff
    style S fill:#2e7d32,color:#fff
    style R fill:#e65100,color:#fff
```

---

</details>

## 🔐 Segurança
<details>
<summary>Clique para expandir / recolher esta se??o</summary>

O legado COBOL é complementado por `bank_core.py`, que mantém a fonte de
verdade financeira em `BANKCORE.db` usando SQLite em modo WAL, `synchronous =
FULL` e transações `BEGIN IMMEDIATE`.

Recursos implementados:

- razão de partidas dobradas e plano de contas;
- valores exclusivamente em centavos, sem `float`;
- idempotência, UUID global, rollback e recuperação pelo journal;
- saldos contábil, disponível, bloqueado e projetado;
- reservas, captura, liberação, compensação futura e estornos parciais;
- histórico de saldo e auditoria encadeados por SHA-256;
- reconciliação, fechamento diário/mensal, integridade, `REINDEX` e backup;
- liquidação dos módulos satélite e agendamentos recorrentes;
- Argon2id, bloqueio progressivo, sessões, TOTP, códigos de recuperação;
- RBAC, titularidade/procuração, papéis PJ e autorização por quatro olhos;
- outbox local para simular e-mail, SMS e notificações sem serviços externos.

`bank_advanced.py` acrescenta:

- cofre AES-256-GCM, rotação de chaves e backups criptografados testáveis;
- tokenização de PAN, cartão virtual rotativo sem persistência de CVV e chaves
  PIX criptográficas;
- mascaramento de CPF/CNPJ, cartão, telefone e e-mail;
- rate limit, favorecido em quarentena, dispositivos confiáveis, blocklist,
  regras antifraude, modo rua, código de coerção, casos e contestações;
- cadastro único KYC, PII/documentos criptografados, validação CPF/CNPJ,
  prova de vida sandbox, beneficiário final, consentimentos, timeline e SLA;
- contas conjuntas, de menor, universitárias, básicas, pré-pagas, PJ,
  subcontas e multimoeda, pacotes, limites, bloqueios e encerramento;
- busca de extratos, OFX, máquina de estados, metadados, anexos criptografados,
  comprovantes e lotes PJ com aprovação.

`bank_pix.py` implementa o sandbox PIX integrado ao razão:

- ciclo de vida de chaves CPF/CNPJ/e-mail/telefone/EVP, portabilidade e posse;
- confirmação de recebedor, limites diurno/noturno/favorecido e contatos;
- payload EMV com CRC16, Copia e Cola e QR estático/dinâmico;
- cobrança aberta/fixa, vencimento, juros, multa e desconto;
- transferência, aproximação demonstrativa, E2E ID e comprovante;
- devolução total/parcial, solicitação, disputa e bloqueio cautelar;
- webhooks assinados, conciliação e histórico persistente.

`bank_openfinance.py` implementa o sandbox Open Finance:

- servidor HTTP local e aplicação testável sem socket;
- clientes de API, autenticação, escopos e rate limit;
- consentimento com autenticação, confirmação, validade, revogação e histórico;
- compartilhamento de cadastro, contas, extratos, cartões, crédito,
  investimentos, câmbio, previdência e seguros;
- importação simulada, agregador e visão financeira multibanco;
- iniciação idempotente de pagamento e encaminhamento de crédito;
- certificados Ed25519, assinatura/verificação e logs com correlation ID;
- OpenAPI 3.1, health/readiness e dados sintéticos determinísticos.

`bank_platform.py` acrescenta serviços operacionais:

- categorização, divisão de compras, orçamentos, metas e saúde financeira;
- notificações persistentes, preferências, templates e suporte com SLA;
- inventário de dados, requisições LGPD, exportação, legal hold e incidentes;
- políticas e casos de compliance, detecção de fracionamento e protocolos;
- dashboards contábeis reais, configurações e relatórios assinados por digest.

Instalação e validação:

```bash
make core-deps
make core-test
python3 bank_core_cli.py init
```

A CLI JSON `bank_core_cli.py` é a ponte estável para automações e módulos
COBOL. Execute `python3 bank_core_cli.py --help` para consultar as operações.
O `BANKMAIN` exige login pelo `bank_security_console.py` antes de exibir o menu.
Nos comandos `create-user` e `login`, a senha é solicitada no terminal; em
automações, use `--password-stdin` com um canal/arquivo protegido. Exemplo:

```sh
python3 bank_core_cli.py login usuario --password-stdin < /run/secrets/bank-password
```

A sintaxe antiga com senha posicional foi removida. `login` grava a sessão em
`BANKSESSION.TMP` e não imprime tokens no JSON de saída.

</details>
## 🚀 Instalação & Execução

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### Pré-requisitos

```bash
# Ubuntu / Debian / WSL2
sudo apt update
sudo apt install -y gnucobol libcob-dev python3 python3-tk make

# Verificar instalação
cobc --version     # GnuCOBOL 3.x
python3 --version  # Python 3.8+
```

### Compilação

```bash
# Compilar todos os módulos
make all

# Saída esperada:
#   bin/BANKACCT.so, BANKTRAN.so ... (módulos dinâmicos)
#   bin/bankmain                     (executável principal)

# Limpar somente artefatos de build
make clean
```

### Execução

<table>
<tr>
<td width="50%">

**🖥️ Interface Gráfica**
```bash
make run-gui

# Ou diretamente:
python3 bank_gui.py
```

A GUI detecta automaticamente se está rodando em WSL e usa `cmd.exe /C py -3` quando necessário.

</td>
<td width="50%">

**⌨️ CLI Direto**
```bash
make run

# Ou:
COB_LIBRARY_PATH=bin ./bin/bankmain
```

Execução interativa diretamente no terminal com menus COBOL nativos.

</td>
</tr>
</table>

### Targets do Makefile

| Target | Descrição |
|--------|-----------|
| `make all` | Compila todos os módulos (`.so` + executável) |
| `make run` | Compila + executa em modo CLI interativo |
| `make run-gui` | Compila + executa a GUI Python/tkinter |
| `make acceptance` | Compila + executa testes de regressão E2E |
| `make acceptance-fast` | Executa testes sem recompilar |
| `make acceptance-finance` | Executa testes de regressão financeira |
| `make clean` | Remove somente os artefatos de build em `bin/` |
| `make install` | Copia `bankmain` para `/usr/local/bin` |

### Flags de Compilação

```makefile
COB_CFLAGS_SAFE = -finline-functions -ggdb3 -pipe -Wdate-time \
                  -Wno-unused -fsigned-char -Wno-pointer-sign \
                  -D_FORTIFY_SOURCE=3
```

---

</details>

## 🧪 Testes Automatizados

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

O sistema possui uma suíte completa de testes de aceitação que executa o binário COBOL real através de um **pseudo-terminal (PTY)** — sem mocks, sem simulações, com comportamento idêntico ao uso manual.

### Arquitetura de Testes

```mermaid
flowchart TB
    subgraph SUITE["acceptance_regression.py"]
        direction LR
        DISC["🔍 discover_active_accounts()\nProbe contas por data (D, D-1, D-2)\nFormato: YYYYMMDD×100 + 0..29"]
        BOOT["🏗️ bootstrap_accounts()\nCria 3 contas QA se < 2 encontradas"]
        RUN["▶️ run_session(inputs, timeout, delay)\nAbre PTY → injeta inputs c/ delay 70ms\n→ captura stdout → retorna string"]
        BAR["🔢 make_valid_barcode()\nGera código 44 dígitos\ncom DV Módulo 10 correto"]
        CHK["✅ check_contains(name, output, tokens)\nVerifica presença de tokens\nna saída do processo"]
    end

    subgraph CASOS["Casos de Teste"]
        TC1["💵 Depósito R$700\n→ 'DEPOSITO REALIZADO'"]
        TC2["🔄 TED R$10\n→ 'TED EFETUADA'"]
        TC3["📄 DOC R$10\n→ 'DOC EFETUADA'"]
        TC4["⚡ PIX R$5\n→ 'PIX EFETUADO'"]
        TC5["💳 Boleto DV válido R$3\n→ 'BOLETO PAGO'"]
        TC6["👥 CRM CRUD completo\nCadastrar → Consultar\nAtualizar → Inativar\n→ 'Status: I'"]
    end

    subgraph PTY["Binário COBOL"]
        direction LR
        BIN["bin/bankmain\n─────────────\nstdin ← inputs (delay 70ms)\nstdout → captura output\nPTY emula terminal real"]
    end

    DISC --> BOOT --> TC1 & TC2 & TC3 & TC4 & TC5 & TC6
    BAR --> TC5
    TC1 & TC2 & TC3 & TC4 & TC5 & TC6 --> RUN
    RUN --> PTY
    RUN --> CHK

    style SUITE fill:#1a237e,color:#fff
    style CASOS fill:#1b5e20,color:#fff
    style PTY fill:#bf360c,color:#fff
```

### Executando os Testes

```bash
# Requer Linux / WSL2 (pty não disponível no Windows nativo)
make acceptance

# Saída esperada:
# [INFO] Active accounts discovered: 3
# [INFO] Account 2026060400 cpf=52998224725 email=qa1@example.com phone=11990000001
# [PASS] Deposito
# [PASS] TED
# [PASS] DOC
# [PASS] PIX
# [PASS] Pagamento Boleto
# [PASS] CRM CRUD
#
# Result: 6/6 checks passed
```

### Contas QA (Bootstrap Automático)

Quando menos de 2 contas ativas são encontradas nos últimos 3 dias, a suíte cria automaticamente:

| Conta | CPF | Agência | Email |
|-------|-----|---------|-------|
| AUTO QA 1 | 12345678909 | 1234 | qa1@example.com |
| AUTO QA 2 | 11144477735 | 1234 | qa2@example.com |
| AUTO QA 3 | 52998224725 | 1234 | qa3@example.com |

---

</details>

## 📊 Métricas & Monitoramento

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### Métricas de Sessão (BANKMAIN)

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `WS-CTR-OPERACOES` | PIC 9(10) | Total de operações realizadas na sessão |
| `WS-CTR-ERROS` | PIC 9(6) | Total de erros encontrados na sessão |
| `WS-CTR-SESSOES` | PIC 9(6) | Contador acumulado de sessões |
| `WS-MET-TEMPO-RESP` | COMP-3 | Tempo médio de resposta (extensível) |
| `WS-MET-THROUGHPUT` | COMP-3 | Throughput de operações (extensível) |
| `WS-MET-DISPONIB` | COMP-3 | Disponibilidade percentual (extensível) |

### Formato do Log de Auditoria

```
YYYYMMDD HHMMSS OP:[opcao] COD:[codigo_retorno]

20260604 143022 OP:1   COD:0000
20260604 143045 OP:2   COD:0000
20260604 143103 OP:2   COD:0001
20260604 143112 OP:0   COD:0000
```

### Códigos de Retorno Padronizados

| Código | Significado |
|--------|-------------|
| `0000` | Sucesso |
| `0001` | Saldo insuficiente |
| `0002` | Conta/CPF não encontrado |
| `0003` | Limite excedido / valor inválido |
| `0004` | Conta bloqueada ou encerrada |
| `0005` | Erro de autenticação |
| `9999` | Erro de sistema (I/O) |

---

</details>

## ⚠️ Limitações Conhecidas

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

> [!IMPORTANT]
> Este sistema foi desenvolvido para fins educacionais e demonstração de arquitetura COBOL.

> [!NOTE]
> Os itens abaixo foram identificados, corrigidos e verificados em uma revisão de nível Distinguished Engineer. A tabela agora reflete o status **atual**.

| Categoria | Problema Original | Status |
|-----------|------------------|--------|
| 🔄 **Atomicidade** | Transferências usavam dois REWRITEs separados, sem transação distribuída | ✅ Corrigido — rollback compensatório adicionado em falha parcial |
| 💾 **Investimentos** | BANKINV era um simulador — aplicações/resgates não persistiam | ✅ Corrigido — arquivo de portfólio `BANKINV.DAT` com persistência total |
| 📊 **DRE** | Valores do DRE simplificado eram fixos | ✅ Corrigido — calculado a partir de dados reais de conta/transação |
| 👤 **Autenticação** | `SENHA-HASH (X(64))` existia mas nunca era preenchido/verificado | ✅ Corrigido — hash/verificação integrados ao BANKAUTH |
| 📱 **Concorrência** | Sem controle de concorrência entre processos | ✅ Corrigido — exclusão mútua via lockfile adicionada |
| 🔑 **Chaves PIX** | Chave aleatória (UUID) não implementada em nenhum módulo | ✅ Corrigido — geração de chave PIX aleatória via UUID |
| 🗄️ **BCB** | Relatório BCB exibia apenas cabeçalho, sem dados no formato SCR | ✅ Corrigido — preenchido conforme layout SCR do BACEN |
| 📧 **BANKCRM** | Email/telefone armazenados nos campos de endereço | ✅ Corrigido — campos dedicados de email/telefone adicionados ao schema |
| 🧮 **Escopo** | Originalmente 15 módulos / ~65 operações | ➕ Expandido para **36 módulos** cobrindo o menu completo **A–Z** (~200+ operações) |

> [!TIP]
> Restrições estruturais ainda inerentes à arquitetura: o sistema continua sendo **single-machine, sincronizado por lockfile** (sem concorrência distribuída em rede), e o ISAM não possui 2PC nativo — a atomicidade é alcançada por escritas compensatórias, não por transações distribuídas verdadeiras.

</details>

## 🛠️ Stack Tecnológico

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

<table>
<thead>
<tr>
<th>Camada</th>
<th>Tecnologia</th>
<th>Versão</th>
<th>Propósito</th>
</tr>
</thead>
<tbody>
<tr>
<td>🔧 <strong>Runtime</strong></td>
<td>GnuCOBOL</td>
<td>3.x</td>
<td>Compilação e execução dos módulos COBOL como shared objects</td>
</tr>
<tr>
<td>🖥️ <strong>GUI</strong></td>
<td>Python 3 + tkinter</td>
<td>3.8+</td>
<td>Interface gráfica nativa multiplataforma com fluxos guiados</td>
</tr>
<tr>
<td>💾 <strong>Storage</strong></td>
<td>ISAM / BDB / VBISAM</td>
<td>—</td>
<td>Arquivos indexados para acesso sequencial e randômico por chave</td>
</tr>
<tr>
<td>🔗 <strong>IPC</strong></td>
<td>subprocess + pty</td>
<td>—</td>
<td>Comunicação GUI↔COBOL via stdin/stdout e pseudo-terminal para testes</td>
</tr>
<tr>
<td>🏗️ <strong>Build</strong></td>
<td>GNU Make</td>
<td>—</td>
<td>Compilação incremental dos módulos .so e executável principal</td>
</tr>
<tr>
<td>🧪 <strong>Testing</strong></td>
<td>Python + pty</td>
<td>—</td>
<td>Testes E2E via pseudo-terminal — sem mocks, binário real</td>
</tr>
<tr>
<td>⚙️ <strong>Flags</strong></td>
<td>COB_CFLAGS</td>
<td>—</td>
<td><code>-D_FORTIFY_SOURCE=3 -ggdb3 -finline-functions -fsigned-char</code></td>
</tr>
<tr>
<td>🐧 <strong>Platform</strong></td>
<td>Linux / WSL2</td>
<td>Ubuntu 20+</td>
<td>Ambiente de compilação e execução; GUI suporta Windows via WSL</td>
</tr>
</tbody>
</table>

---

</details>

## 🧩 Módulos Adicionais (FX a Doações)

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

> 21 módulos adicionados aos 15 originais, completando as opções de menu **E–G, I–Z** (suíte bancária completa de A a Z). Cada módulo possui seu próprio arquivo indexado `.DAT` — nenhuma alteração no schema do `BANKACCT.DAT` original.

<details>
<summary><strong>💱 E–G — Câmbio, Seguros, Consórcio</strong> (BANKFX · BANKSEG · BANKCONS)</summary>

| Módulo | Menu | Finalidade | Operações Principais |
|--------|------|------------|----------------------|
| **BANKFX** | E | Câmbio e conversão de moedas | Cotações compra/venda (USD/EUR/GBP/ARS…), simulação de spread, cálculo de IOF, histórico de conversões |
| **BANKSEG** | F | Seguros (vida, residencial, auto, viagem) | Simulação de cotação por perfil, contratação de apólice, pagamento de prêmio, abertura de sinistro, consulta de apólices |
| **BANKCONS** | G | Consórcio (veículos/imóveis/serviços) | Simulação de grupo, adesão, registro de lance, sorteio de contemplação, pagamento de parcelas |

</details>

<details>
<summary><strong>🏦 I–M — Previdência, Débito, Capitalização, Limites, Notificações</strong> (BANKPREV · BANKDEB · BANKCAP · BANKLIM · BANKNOTIF)</summary>

| Módulo | Menu | Finalidade | Operações Principais |
|--------|------|------------|----------------------|
| **BANKPREV** | I | Previdência privada (PGBL/VGBL) | Contratação de plano, aportes, consulta de saldo/rentabilidade, simulação de resgate, comparação de regimes tributários |
| **BANKDEB** | J | Cadastro de débito automático | Cadastrar/cancelar débitos recorrentes (concessionárias, assinaturas), consulta de vencimentos, histórico de pagamentos |
| **BANKCAP** | K | Títulos de capitalização | Compra de plano, simulação de sorteio mensal, resgate, consulta de títulos ativos |
| **BANKLIM** | L | Gestão de limites de crédito | Consulta de limite, solicitação de aumento (score por renda), limite temporário, extrato de uso |
| **BANKNOTIF** | M | Central de notificações e alertas | Configuração de preferências (SMS/email/push), histórico de alertas, marcar como lido, gatilhos de saldo baixo/vencimento |

</details>

<details>
<summary><strong>🧾 N–R — Informe de Rendimentos, Cheques, FGTS, Cobrança, Cheque Especial</strong> (BANKTAX · BANKCHQ · BANKFGTS · BANKCOB · BANKOVD)</summary>

| Módulo | Menu | Finalidade | Operações Principais |
|--------|------|------------|----------------------|
| **BANKTAX** | N | Informe de Rendimentos (IR) anual | Relatório anual de rendimentos/IRRF, resumo de despesas dedutíveis, simulação de DARF, status da declaração |
| **BANKCHQ** | O | Gestão de talão de cheques | Solicitação de talão, consulta de cheque individual, sustação, histórico de uso |
| **BANKFGTS** | P | Consulta FGTS e simulação de saque | Consulta de saldo, extrato de rendimento mensal, simulação de saque-aniversário, solicitação de saque |
| **BANKCOB** | Q | Cobrança bancária registrada | Emissão de boleto registrado, consulta de pagador, baixa/liquidação, relatório de carteira em atraso |
| **BANKOVD** | R | Cheque especial / crédito rotativo | Contratação de limite, simulação de uso com IOF diário + juros, extrato, liquidação |

</details>

<details>
<summary><strong>💰 S–W — Caixinhas, Consignado, Score, Cashback, Renegociação</strong> (BANKPOUP · BANKCONSIG · BANKSCORE · BANKCASHBACK · BANKRENEG)</summary>

| Módulo | Menu | Finalidade | Operações Principais |
|--------|------|------------|----------------------|
| **BANKPOUP** | S | Caixinhas/cofrinhos (metas de poupança) | Criar meta (nome/valor/prazo), depositar, sacar, consulta de progresso (% da meta, rendimento simulado de 105% do CDI), encerrar com devolução |
| **BANKCONSIG** | T | Crédito consignado | Verificação de margem (limite legal 30%/35%), simulação por convênio (taxas INSS/Servidor/Militar/CLT), contratação, pagamento de parcela, quitação antecipada (desconto de 8%) |
| **BANKSCORE** | U | Motor de score de crédito (0–1000) | Consulta/recálculo de score (renda, pontualidade, tempo de relacionamento, endividamento), classificação A–E, detalhamento de fatores, simulação de impacto de dívidas, dicas de melhoria |
| **BANKCASHBACK** | V | Cashback e programa de fidelidade | Registro de compra com % por categoria (supermercado 2%/combustível 3%/farmácia 4%/restaurante 1,5%/outros 0,5%), consulta de saldo, resgate, catálogo de pontos, níveis Bronze→Platina |
| **BANKRENEG** | W | Renegociação de dívidas | Simulação com desconto escalonado por dias em atraso (10–70%), fechamento de acordo, consulta, pagamento de parcela, quitação à vista (desconto adicional de 10%) |

</details>

<details>
<summary><strong>🏢 X–Z — Portabilidade, Conta PJ/MEI, Doações</strong> (BANKPORT · BANKPJ · BANKDOA)</summary>

| Módulo | Menu | Finalidade | Operações Principais |
|--------|------|------------|----------------------|
| **BANKPORT** | X | Portabilidade (salário/crédito/conta) | Solicitação de portabilidade salarial, portabilidade de crédito com comparação de taxas e estimativa de economia, portabilidade de conta (migração de PIX/débito automático), consulta/cancelamento de solicitações |
| **BANKPJ** | Y | Conta digital PJ/MEI | Abertura de conta (CNPJ, regime MEI/SIMPLES/PRESUMIDO com limite automático de R$ 81 mil/R$ 4,8 milhões), consulta de dados, emissão de guia DAS, registro de faturamento mensal com alerta de limite, relatório para contador, faixas de enquadramento |
| **BANKDOA** | Z | Doações e contribuições sociais | Doação única/recorrente, histórico com totais, emissão de recibo dedutível do IR, lista de instituições parceiras, cancelamento de doação recorrente |

</details>

---

</details>

## 🔐 Segurança

<details>
<summary>▶️ <strong>Clique para expandir / recolher esta seção</strong></summary>

### Controles Implementados

| Controle | Onde | Mecanismo |
|----------|------|-----------|
| 🔏 **Validação de Identidade** | BANKACCT | CPF com algoritmo completo (2 DV) + rejeição de sequências inválidas |
| 🔒 **Controle de Status** | BANKTRAN, BANKTRF, BANKPAY | `STATUS = 'A'` verificado antes de qualquer débito/crédito |
| 🛡️ **Validação de Saldo** | BANKTRAN, BANKTRF, BANKPAY | `disponível = saldo + limite` verificado antes de cada operação |
| ⏰ **Limite PIX Noturno** | BANKTRAN | R$ 1.000 entre 22h00–06h00 via `CURRENT-DATE(9:4)` |
| 🔑 **Validação de Boleto** | BANKPAY | Módulo 10 obrigatório — rejeita boletos inválidos antes do débito |
| 📋 **Trilha de Auditoria** | BANKMAIN | Cada operação do menu registrada em `BANKAUDT.LOG` com timestamp |
| 🆔 **IDs Únicos de Transação** | BANKTRAN, BANKTRF | `YYYYMMDDHHMMSS × 10 + seq` — sem colisão entre sessões |
| 🔄 **REWRITE Condicional** | BANKACCT | Bloqueio/Desbloqueio somente grava quando status efetivamente muda |
| 🏗️ **Hardening de Compilação** | Makefile | `-D_FORTIFY_SOURCE=3 -fsigned-char -ggdb3 -pipe -Wno-pointer-sign` |
| 📊 **Contagem de Erros** | BANKMAIN | `WS-CTR-ERROS` incrementado a cada falha detectada na sessão |

### Limitações de Segurança Conhecidas

> [!CAUTION]
> As seguintes limitações existem no sistema atual. **Não use em produção sem endereçá-las.**

| # | Limitação | Impacto | Recomendação |
|---|-----------|---------|--------------|
| 🔴 1 | **Autorização não aplicada a cada operação** — `BANKMAIN` autentica pela camada Python, mas os módulos COBOL não propagam identidade/papel nem validam acesso por conta; comandos financeiros diretos da CLI também não exigem sessão | Um usuário autenticado ou chamador local da CLI pode operar números de conta sem autorização individual; não é seguro para uso multiusuário/produção | Propagar sessão validada e impor papel e acesso à conta em cada operação COBOL/Python; adicionar testes negativos antes de liberar |
| 🔴 2 | **Transferências não atômicas** — débito e crédito são dois REWRITEs independentes | Risco de perda de fundos se o processo morrer entre os dois escritas | Implementar journaling antes-depois ou adaptar 2-Phase Commit |
| 🟡 3 | **Session ID previsível** — gerado com `RANDOM(DATA_ATUAL)` — mesma semente no mesmo dia | Sessões do mesmo dia têm IDs idênticos | Usar `/dev/urandom` via módulo utilitário em C |
| ✅ 4 | **Truncamento do log de auditoria** — o menu `BANKADM` truncava `BANKAUDT.LOG` | Um operador podia apagar evidências de fraude | Corrigido: removidas a opção e a rotina; arquivo externo append-only continua sendo requisito operacional |
| 🟠 5 | **Email/telefone em campos de endereço no CRM** — mapeamento semântico incorreto | Dados em posições não intuitivas, dificulta manutenção | Adicionar campos `EMAIL (X(80))` e `TELEFONE (X(15))` ao registro de cliente |

---

</details>
