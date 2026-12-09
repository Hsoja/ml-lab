import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.neuron import neuron  # noqa: E402

W = [2.5, 2.0, -3.5]
B = -1.6


def test_gym_example():
    z, p = neuron([0.9, 0.7, 0.2], W, B)
    assert z == pytest.approx(1.35)
    assert p == pytest.approx(0.794, abs=0.001)


def test_legs_high_gives_rest_day():
    z, p = neuron([0.9, 0.7, 0.9], W, B)
    assert z == pytest.approx(-1.10)
    assert p == pytest.approx(0.25, abs=0.001)


@pytest.mark.parametrize("x", [[], [0.9, 0.7], [1.1, 0.5, 0.5], [-0.1, 0.5, 0.5],
                               [math.nan, 0.5, 0.5], [math.inf, 0.5, 0.5]])
def test_invalid_inputs(x):
    with pytest.raises(ValueError):
        neuron(x, W, B)


def test_invalid_bias():
    with pytest.raises(ValueError):
        neuron([0.5, 0.5, 0.5], W, math.nan)


# --- Pruebas estáticas del frontend (MODO A) ---
import base64
import hashlib
import json
import re
import shutil
import subprocess

FRONTEND = Path(__file__).resolve().parents[2] / "frontend"
FORBIDDEN = [r"innerHTML", r"outerHTML", r"insertAdjacentHTML", r"\beval\s*\(", r"new Function",
             r"\bfetch\s*\(", r"XMLHttpRequest", r"WebSocket", r"document\.cookie", r"localStorage", r"sessionStorage", r"http://"]


def _frontend_files():
    return [p for p in FRONTEND.rglob("*") if p.suffix in {".html", ".js", ".css"}]


@pytest.mark.parametrize("pattern", FORBIDDEN)
def test_no_forbidden_apis(pattern):
    for f in _frontend_files():
        text = f.read_text(encoding="utf-8")
        # 'http://' permitido solo como namespace SVG del estándar
        text = text.replace("http://www.w3.org/2000/svg", "")
        assert not re.search(pattern, text), f"{pattern} found in {f.name}"


def test_pages_have_strict_csp_and_no_external_or_inline_scripts():
    for page in FRONTEND.glob("*.html"):
        html = page.read_text(encoding="utf-8")
        if not html.strip():  # páginas de fases futuras, aún vacías
            continue
        assert "default-src 'none'" in html and "unsafe-inline" not in html
        assert not re.search(r"<script(?![^>]*\bsrc=)", html), f"inline script in {page.name}"
        assert not re.search(r"(src|href)=\"https?:", html), f"external resource in {page.name}"


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_js_matches_python():
    code = ("const n=require(process.argv[1]);"
            "console.log(JSON.stringify(n.neuron([0.9,0.7,0.2])))")
    out = subprocess.run(["node", "-e", code, str(FRONTEND / "js" / "neuron.js")],
                         capture_output=True, text=True, check=True).stdout
    js = json.loads(out)
    z, p = neuron([0.9, 0.7, 0.2], W, B)
    assert js["z"] == pytest.approx(z) and js["p"] == pytest.approx(p)


def test_script_hash_in_csp_matches_file():
    html = (FRONTEND / "neuron.html").read_text(encoding="utf-8")
    digest = base64.b64encode(hashlib.sha256((FRONTEND / "js" / "neuron.js").read_bytes()).digest()).decode()
    assert f"script-src 'sha256-{digest}'" in html
    assert f'integrity="sha256-{digest}"' in html


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_node_parity_file_passes():
    subprocess.run(["node", str(FRONTEND / "js" / "neuron.test.js")], check=True)
