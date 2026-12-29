from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_responde_ok():
    resposta = client.get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok"}


def test_buscar_com_resultado():
    resposta = client.get("/buscar", params={"q": "vpn"})

    assert resposta.status_code == 200
    resultados = resposta.json()["resultados"]
    assert [r["arquivo"] for r in resultados] == ["vpn-nao-conecta.md"]
    assert "# VPN não conecta" in resultados[0]["trechos"]


def test_buscar_sem_resultado():
    resposta = client.get("/buscar", params={"q": "termo-inexistente"})

    assert resposta.status_code == 200
    assert resposta.json() == {"termo": "termo-inexistente", "resultados": []}
