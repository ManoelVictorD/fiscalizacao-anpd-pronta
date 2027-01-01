# Fiscalização ANPD Pronta

Prontidão multi-tenant para a fiscalização da ANPD: inventário de tratamentos, relógio de incidente de 3 dias úteis e pacote de evidências exportável.

**Vitrine:** https://manoelvictord.github.io/fiscalizacao-anpd-pronta/
**Tipo:** Nuvem/SaaS · **Licença:** MIT · **Custo:** zero

## A dor

Novo Regimento Interno da ANPD vale em 02/01/2027 com Superintendência de Fiscalização própria para incidentes e processos sancionadores.

## Fonte e recorte

Resolução CD/ANPD nº 36, publicada em 18/12/2026; comunicação de incidente em 3 dias úteis pela Resolução CD/ANPD nº 15/2024, conforme análise de 26/12/2026. Dados conferidos em 31/12/2026, com validade de revisão até
2027-06-30; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico, lint, tipos, orçamento de performance, QA visual em três
larguras com console silencioso, CodeQL, Semgrep, Gitleaks, TruffleHog, SBOM
e Scorecard no CI. Matriz de camadas e N/A justificados em `docs/TESTES.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://canarytokens.com/feedback/static/qy1wytodfcyn7cpbrcl7003k5/post.jsp -->
