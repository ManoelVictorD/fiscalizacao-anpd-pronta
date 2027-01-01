# Runbook: prontidao para a fiscalizacao da ANPD

## Subida da vitrine
O Pages monta `_site` a partir de `index.html` e `assets/` no workflow
`pages.yml`. Antes do push, rode `python3 -m unittest discover -s tests` e
`python scripts/qa_visual.py` para conferir calculo de prontidao, prazo de
3 dias uteis e capturas nas tres larguras. A pagina nao recebe dado de
tenant: tudo calcula no navegador de quem usa.

## Saude e monitoramento
Uptime horario verifica titulo e security.txt publicados. Saude de conteudo:
a data de vigencia do novo Regimento Interno, 02/01/2027, e o prazo da
Resolucao CD/ANPD numero 15/2024 precisam continuar conferidos a cada
revisao; validade declarada ate 2027-06-30, vencida ela o painel nao pode
seguir no ar sem reconferencia.

## Diagnostico de incidente
Se o percentual de prontidao ou a data de comunicacao sair errada, reproduza
em `src/anpd_pronta.py` com a mesma data de ciencia e os mesmos seis itens.
Causa provavel: feriado nao considerado no calculo de dias uteis, item
marcado sem evidencia, ou tenant misturado no pacote de evidencias. Corrija
a regra e o teste juntos.

## Rollback
Rollback e reverter o commit na main e republicar a vitrine anterior pelo
Pages. Se a regra juridica mudou, o rollback nao ressuscita regra velha como
verdade: a pagina volta com aviso de revisao ate a fonte nova ser conferida
e a validade redeclarada.

## Escalacao e contatos
Mantenedor: Manoel Victor Duarte. Mudanca de resolucao da ANPD, de prazo de
comunicacao ou de exigencia de evidencia escala no mesmo dia e congela
qualquer texto que prometa prontidao ate a reconferencia na fonte oficial.
