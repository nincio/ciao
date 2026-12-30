from fastapi.testclient import TestClient

from app import __version__
from app.main import app

client = TestClient(app)


def test_home_mostra_saluto_e_versione():
    risposta = client.get("/")

    assert risposta.status_code == 200
    assert risposta.headers["content-type"].startswith("text/html")
    assert "Ciao, questa versione è arrivata da sola" in risposta.text
    assert f"Versione {__version__}" in risposta.text


def test_salute():
    risposta = client.get("/salute")

    assert risposta.status_code == 200
    assert risposta.json() == {"stato": "ok"}
