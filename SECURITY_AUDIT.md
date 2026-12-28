# Reconciliacao da auditoria - bank_system

Data: 10/12/2026

Este suplemento preserva o relatorio preexistente em [CLAUDE.md](CLAUDE.md) e reconcilia a cobertura dele com o inventario global. Nenhum arquivo de codigo foi alterado nesta reconciliacao.

## Cobertura atual

- O inventario atualizado contem 1.417 caminhos, incluindo este relatorio e o indice local.
- 500 arquivos de texto, codigo, configuracao ou documentacao foram cobertos por leitura integral e revisao estatica: 499 arquivos ja existentes na auditoria anterior e este suplemento. O indice registra SHA-256 desses arquivos para identificar a versao revisada.
- 916 caminhos foram classificados somente por metadados: caches, builds, binarios, saidas temporarias, dados financeiros locais e configuracao pessoal. O indice deixa o hash vazio nesses caminhos para evitar ler seu conteudo.
- O indice usa uma linha de autorreferencia sem hash; portanto, o total de linhas e 1.417 e o arquivo nao tenta calcular o proprio SHA-256.
- Os 34 artefatos que estavam marcados como lidos, mas sem revisao semantica, foram classificados pelo caminho e tipo como saidas de teste, dados/logs locais ou manifests. Esta reconciliacao nao abriu seus conteudos.
- Dois arquivos `.DAT.1`, quatro auxiliares ignorados (`.DUMP`, SQLite `-shm`/`-wal`) e o arquivo de relatorio vazio foram mantidos como metadados; a configuracao local `.claude/settings.local.json` foi preservada sem leitura. Nenhum dado foi removido ou modificado nesta etapa.

## Achados

O relatorio anterior documenta seis correcoes HIGH, validacoes anteriores de Ruff/pytest e uma decisao arquitetural. Continuam abertos dois HIGHs arquiteturais:

1. As operacoes financeiras nao recebem identidade, papel e autorizacao de conta validados por uma fronteira comum em todos os caminhos Python e COBOL.
2. A transferencia COBOL grava debito e credito em operacoes separadas e pode ficar incompleta apos uma interrupcao.

O plano de migracao e os criterios de aceite estao em [ADR-001](docs/adr/ADR-001-legacy-ledger-security.md). Nao e seguro declarar o sistema pronto para uso financeiro por varios usuarios em producao enquanto esses itens permanecerem abertos.

## Validacao desta reconciliacao

- Inventario anterior: 1.415 caminhos; todos existem e os tamanhos coincidem com o manifesto antes desta alteracao.
- Indice local: 1.416 arquivos existentes listados; hashes somente nos 500 arquivos de leitura integral, mais a linha de autorreferencia do indice.
- Nenhum teste, build, executavel COBOL, aplicacao ou migracao de dados foi executado nesta etapa.
- Os resultados historicos de testes/build em `CLAUDE.md` nao foram repetidos nem revalidados aqui.
