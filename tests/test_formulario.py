"""Página web de solicitudes LOTAIP (informes/solicitud.html).

Garantías de privacidad que no pueden romperse por accidente: la página arma la
carta en el navegador y nunca envía, guarda ni pone en la URL el nombre, la
cédula o el correo de quien la usa (LOPDP art. 10, minimización). Además, los
plazos que calcula en JavaScript deben ser los mismos que calcula Python.
"""

import json
import random
import re
import shutil
import subprocess
import tomllib
from datetime import date, timedelta
from importlib import resources
from pathlib import Path

import pytest

from veeduria import solicitud

RAIZ = Path(__file__).parent.parent


def cfg() -> dict:
    with resources.files("veeduria").joinpath("datos/normas.toml").open("rb") as f:
        return tomllib.load(f)


def entidades() -> list[dict]:
    salida = []
    for ruta in sorted((RAIZ / "entidades").glob("*.toml")):
        with open(ruta, "rb") as f:
            e = tomllib.load(f)
        e["clave"] = ruta.stem
        salida.append(e)
    return salida


@pytest.fixture(scope="module")
def html(tmp_path_factory) -> str:
    ruta = tmp_path_factory.mktemp("f") / "solicitud.html"
    solicitud.generar_formulario(cfg=cfg(), entidades=entidades(), destino=ruta)
    return ruta.read_text(encoding="utf-8")


def script(html: str) -> str:
    return re.search(r"<script>(.*?)</script>", html, re.S).group(1)


def test_no_hace_peticiones_ni_guarda_nada(html):
    js = script(html)
    prohibido = r"\bfetch\(|XMLHttpRequest|sendBeacon|WebSocket|EventSource|localStorage|sessionStorage|indexedDB|document\.cookie|navigator\.share"
    assert not re.search(prohibido, js)
    # Nada se carga de fuera: ni scripts, ni estilos, ni imágenes, ni fuentes.
    assert not re.search(r"""(?:src|href)\s*=\s*["']https?://[^"']+["'][^>]*>\s*</script>|<link[^>]+href=["']https?://|<img[^>]+src=["']https?://|@import|url\(https?:""", html)
    assert "connect-src 'none'" in html and "form-action 'none'" in html


def test_los_datos_personales_no_van_a_la_url(html):
    js = script(html)
    # La URL solo se lee (pedido y entidad), nunca se escribe.
    assert not re.search(r"history\.(push|replace)State|location\s*(\.href|\.search|\.hash)?\s*=|location\.assign|location\.replace", js)
    assert re.findall(r"q\.get\(\"(\w+)\"\)", js) and set(re.findall(r"q\.get\(\"(\w+)\"\)", js)) <= {"pedido", "entidad"}
    # El formulario no se puede enviar a ninguna parte.
    assert "<form" in html and " action=" not in html and 'method="post"' not in html.lower()
    assert re.findall(r"<button\b[^>]*>", html) and all('type="button"' in b for b in re.findall(r"<button\b[^>]*>", html))


def test_los_enlaces_externos_no_filtran_la_pagina(html):
    externos = re.findall(r"<a\b[^>]*href=\"https?://[^\"]+\"[^>]*>", html)
    assert externos and all("noreferrer" in a for a in externos)
    assert '<meta name="referrer" content="no-referrer">' in html


def test_textos_legales_salen_de_normas(html):
    normas, _ = solicitud.datos_formulario(cfg(), entidades())
    incrustado = json.loads(re.search(r"const NORMAS = (\{.*?\});\n", html).group(1))
    assert incrustado == normas
    for clave in ("base_derecho", "base_formato", "base_reserva", "texto_plazo_solicitud"):
        assert normas["textos"][clave] == cfg()["lotaip"][clave]


def test_json_incrustado_no_cierra_el_script():
    t = solicitud._json_seguro({"x": "</script><b>&"})
    assert "</" not in t and "<" not in t and json.loads(t) == {"x": "</script><b>&"}


NODE = shutil.which("node")


def correr_js(html: str, codigo: str):
    """Ejecuta en Node la parte pura del script (plazos y cédula), sin DOM."""
    js = script(html)
    puro = js[: js.index("const $ = id")]  # todo lo anterior no toca el documento
    r = subprocess.run([NODE, "-e", puro + "\n" + codigo], capture_output=True, text=True, timeout=60, check=True)
    return json.loads(r.stdout)


@pytest.mark.skipif(not NODE, reason="node no instalado")
def test_plazos_js_iguales_a_python(html):
    c = cfg()
    rng = random.Random(20261219)
    inicio = date(2025, 1, 1)
    fechas = [inicio + timedelta(days=rng.randrange(0, 3 * 365)) for _ in range(150)]
    fechas += [date(2025, 12, 1), date(2025, 12, 24), date(2026, 12, 23), date(2026, 2, 13), date(2027, 12, 30)]
    casos = [(f.isoformat(), locales) for f in fechas for locales in ([], ["2025-12-05", "2026-12-04"])]
    js = correr_js(html, f"console.log(JSON.stringify({json.dumps(casos)}.map(([f, l]) => calcularPlazos(f, l))))")
    for (f, locales), j in zip(casos, js):
        py = solicitud.calcular_plazos(date.fromisoformat(f), c, locales)
        esperado = {k: v.isoformat() if isinstance(v, date) else v for k, v in py.items()}
        assert j == esperado, (f, locales)


def cedula_py(c: str) -> bool:
    if not re.fullmatch(r"\d{10}", c):
        return False
    prov = int(c[:2])
    if not (1 <= prov <= 24 or prov == 30) or int(c[2]) >= 6:
        return False
    suma = 0
    for i in range(9):
        v = int(c[i]) * (2 if i % 2 == 0 else 1)
        suma += v - 9 if v > 9 else v
    return (10 - suma % 10) % 10 == int(c[9])


@pytest.mark.skipif(not NODE, reason="node no instalado")
def test_cedula_js_igual_a_referencia(html):
    rng = random.Random(7)
    muestras = [f"{rng.randrange(0, 10**10):010d}" for _ in range(400)]
    # Mitad válidas por construcción: 9 dígitos al azar con provincia y tipo correctos + verificador.
    for _ in range(200):
        base = f"{rng.randint(1, 24):02d}{rng.randint(0, 5)}{rng.randrange(0, 10**6):06d}"
        for d in range(10):
            if cedula_py(base + str(d)):
                muestras.append(base + str(d))
                break
    muestras += ["", "123", "17123456789", "abcdefghij"]
    js = correr_js(html, f"console.log(JSON.stringify({json.dumps(muestras)}.map(cedulaValida)))")
    assert js == [cedula_py(m) for m in muestras]
    assert sum(js) >= 200
