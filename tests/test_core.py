import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest
from datetime import date

from anpd_pronta import avaliar, prazo_incidente


class TestAnpd(unittest.TestCase):
    def test_prazo_dia_util(self):
        self.assertEqual(prazo_incidente(date(2027, 1, 4)), date(2027, 1, 7))

    def test_prazo_atravessa_fim_de_semana(self):
        self.assertEqual(prazo_incidente(date(2027, 1, 8)), date(2027, 1, 13))

    def test_prontidao_total(self):
        dados = {i: True for i in
                 ("inventario", "canal_encarregado", "registro_incidentes",
                  "medidas_seguranca", "treinamento", "contratos_operadores")}
        self.assertEqual(avaliar(dados)["prontidao_pct"], 100)

    def test_prontidao_parcial(self):
        r = avaliar({"inventario": True, "ciencia_incidente": "2027-01-04"})
        self.assertEqual(r["prontidao_pct"], 17)
        self.assertEqual(r["prazo_comunicacao"], "2027-01-07")
        self.assertEqual(r["guarda_registro_anos"], 5)

    def test_data_invalida(self):
        self.assertFalse(avaliar({"ciencia_incidente": "04/01/2027"})["ok"])
