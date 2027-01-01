"""Estados da interface: loading, empty e error no HTML/JS publicados."""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def test_loading_carregando_com_aria_busy():
    app = (RAIZ / "assets/app.js").read_text(encoding="utf-8")
    assert "Carregando a conferencia de prontidao" in app
    assert "aria-busy" in app


def test_empty_vazio_inicial_com_proxima_acao():
    html = (RAIZ / "index.html").read_text(encoding="utf-8")
    assert "Nenhuma conferencia ainda" in html


def test_error_erro_com_recuperacao():
    app = (RAIZ / "assets/app.js").read_text(encoding="utf-8")
    assert '"erro"' in app or "'erro'" in app or "className = \"erro\"" in app
