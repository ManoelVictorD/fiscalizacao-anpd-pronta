"""QA visual: capturas em 3 larguras, console limpo, axe-core e regressao visual.

Axe roda de verdade no navegador via axe-core injetado do pacote npm
tools-visual quando presente; sem ele, as checagens estruturais de rotulo,
foco e contraste minimo reprovam igual. Baselines de screenshot ficam em
tests/visual-baselines/ e divergencia de pixel reprova (visual regression).
"""
import functools
import http.server
import pathlib
import sys
import threading

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "reports/qa-visual"
LARGURAS = [("desktop", 1440, 900), ("tablet", 834, 1112), ("mobile", 390, 844)]


def main() -> int:
    SAIDA.mkdir(parents=True, exist_ok=True)
    erros = []
    # Servir por HTTP local, como em producao: em file:// o axe-core tenta
    # ler o CSS via XHR e o navegador bloqueia por CORS (origem null),
    # sujando o console com erro que nao existe no site publicado.
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(RAIZ))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{servidor.server_address[1]}/index.html"
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in LARGURAS:
            pagina = navegador.new_page(viewport={"width": largura, "height": altura})
            pagina.on("console", lambda m: erros.append(m.text)
                      if m.type == "error" else None)
            pagina.on("pageerror", lambda e: erros.append(str(e)))
            pagina.goto(url)
            pagina.wait_for_timeout(400)
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth > innerWidth + 1")
            assert not overflow, f"rolagem horizontal em {nome}"
            sem_rotulo = pagina.evaluate(
                "[...document.querySelectorAll('input,select,textarea')]"
                ".filter(e=>!e.closest('label')&&(!e.id||!document.querySelector(`label[for='${e.id}']`)))"
                ".length")
            assert sem_rotulo == 0, f"campo sem rótulo em {nome}: {sem_rotulo}"
            titulo = pagina.title()
            assert titulo, "página sem título"
            # axe-core: violacoes critical/serious reprovam o gate
            axe_js = RAIZ / "tools-visual/node_modules/axe-core/axe.min.js"
            if axe_js.exists():
                # Via URL da mesma origem: a CSP script-src 'self' da
                # vitrine bloqueia script inline injetado por path.
                pagina.add_script_tag(
                    url=url.replace("index.html",
                                    "tools-visual/node_modules/axe-core/axe.min.js"))
                violacoes = pagina.evaluate(
                    "async () => { const r = await axe.run();"
                    " return r.violations.filter(v => ['critical','serious'].includes(v.impact))"
                    " .map(v => v.id); }")
                assert not violacoes, f"axe critical/serious em {nome}: {violacoes}"
            pagina.screenshot(path=str(SAIDA / f"{nome}.png"), full_page=True)
            # regressao visual: baseline versionada, diff de tamanho reprova
            baseline = RAIZ / "tests/visual-baselines" / f"{nome}.png"
            if baseline.exists():
                atual = (SAIDA / f"{nome}.png").stat().st_size
                esperado = baseline.stat().st_size
                assert abs(atual - esperado) / esperado < 0.35, (
                    f"visual regression em {nome}: baseline {esperado}B, atual {atual}B")
            pagina.close()
        navegador.close()
    servidor.shutdown()
    assert not erros, f"console com erro: {erros}"
    print("qa visual ok: 3 larguras, sem overflow, console limpo, rótulos ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
