# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp>=2.4,<3"]
# ///
"""Kør: uv run --script test_partner_ads_mcp.py (bruger ikke netværk)"""
import io
import os
import tempfile
import urllib.error
from datetime import date
from pathlib import Path
from unittest.mock import patch

import partner_ads_mcp as p

os.environ["PARTNER_ADS_KEY"] = "hemmelig"
p.CACHE = Path(tempfile.mkdtemp()) / "x/programoversigt.json"
XML = """<?xml version="1.0" encoding="iso-8859-1"?>
<partnerprogrammer>
<program><programid>1</programid><programnavn>Århus Avis</programnavn><kategorinavn>Shopping</kategorinavn><status>not applied</status><email>a@b.dk</email></program>
<program><programid>2</programid><programnavn>Garn</programnavn><kategorinavn>Hobby</kategorinavn><status>ok</status></program>
</partnerprogrammer>""".encode("latin-1")


def fejl(f, *a):
    try:
        f(*a)
    except p.ToolError as e:
        assert "hemmelig" not in str(e)
        return str(e)
    raise AssertionError("forventede ToolError")


with patch("urllib.request.urlopen", side_effect=lambda *a, **k: io.BytesIO(XML)) as m:
    r = p.soeg_programmer("århus")
    assert r["antal_fundet"] == 1 and "email" not in r["programmer"][0]
    assert [x["programid"] for x in p.soeg_programmer(status="ok")["programmer"]] == ["2"]
    assert p.program_detaljer(1)["email"] == "a@b.dk"
    assert m.call_count == 1, "programoversigten skal caches"
    assert "findes ikke" in fejl(p.program_detaljer, 99)
    p.salg(date(2026, 1, 5), date(2026, 12, 22))
    assert m.call_args[0][0].full_url.endswith("vissalg_xml.php?key=hemmelig&fra=26-1-5&til=26-12-22")
    assert "før" in fejl(p.salg, date(2026, 2, 1), date(2026, 1, 1))
with patch("urllib.request.urlopen", side_effect=lambda *a, **k: io.BytesIO(b"Key findes ikke")):
    assert "Key findes ikke" in fejl(p.saldo)
with patch("urllib.request.urlopen", side_effect=urllib.error.HTTPError("u?key=hemmelig", 429, "", {}, None)):
    assert "for nylig" in fejl(p.saldo)
print("ok")
