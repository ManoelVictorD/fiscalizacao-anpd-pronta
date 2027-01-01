# Resposta a incidente: Fiscalizacao ANPD Pronta

## O que conta como incidente aqui
Dado de tenant exposto a outro tenant, prazo de comunicacao calculado errado
(3 dias uteis da ciencia, Resolucao CD/ANPD numero 15/2024), pacote de
evidencias com item de outra empresa, ou pagina publicando regra revogada
como se fosse vigente apos 02/01/2027.

## Primeiras 4 horas
1. Congelar publicacao nova da vitrine e registrar o horario da deteccao.
2. Reproduzir com tenant sintetico em `src/anpd_pronta.py`, nunca com dado
   real de empresa.
3. Se houve exposicao entre tenants, tratar como incidente de dados pessoais
   e preparar comunicacao a ANPD e aos titulares no relogio de 3 dias uteis.
4. Rollback da vitrine para a versao anterior com aviso de revisao, conforme
   docs/RUNBOOK.md.

## Contencao e correcao
Corrigir a regra e o teste juntos, provar isolamento entre tenants na suite
e so republicar com CI verde. Causa raiz e linha do tempo entram no
CHANGELOG; nenhum incidente fecha so com a pagina de volta no ar.

## Escalacao
Mantenedor: Manoel Victor Duarte. Incidente com dado pessoal escala no mesmo
dia para o encarregado de dados e para o canal de seguranca do SECURITY.md.
