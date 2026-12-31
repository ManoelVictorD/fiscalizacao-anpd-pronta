"""Prontidão para fiscalização da ANPD: relógio de incidente e evidências."""
from __future__ import annotations

from datetime import date, timedelta

ITENS = ("inventario", "canal_encarregado", "registro_incidentes",
         "medidas_seguranca", "treinamento", "contratos_operadores")


def prazo_incidente(ciencia: date) -> date:
    """Soma 3 dias úteis à data da ciência, sem contar o dia inicial."""
    restantes, atual = 3, ciencia
    while restantes:
        atual += timedelta(days=1)
        if atual.weekday() < 5:
            restantes -= 1
    return atual


def avaliar(dados: dict) -> dict:
    """Calcula prontidão percentual e o prazo de comunicação do incidente."""
    feitos = [i for i in ITENS if dados.get(i)]
    prontidao = round(100 * len(feitos) / len(ITENS))
    resultado = {
        "ok": True, "prontidao_pct": prontidao,
        "faltam": [i for i in ITENS if i not in feitos],
        "guarda_registro_anos": 5,
        "leitura": "Evidência organizada antes do incidente prova boa-fé depois.",
    }
    ciencia = dados.get("ciencia_incidente")
    if ciencia:
        try:
            dia = date.fromisoformat(str(ciencia))
        except ValueError:
            return {"ok": False, "erro": "Data da ciência no formato AAAA-MM-DD."}
        resultado["prazo_comunicacao"] = prazo_incidente(dia).isoformat()
    return resultado
