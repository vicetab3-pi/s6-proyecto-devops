from src.app import app


def test_health_endpoint():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"


def test_documentos_endpoint_y_filtro():
    client = app.test_client()
    resp = client.get("/api/documentos")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["total"] >= 1
    assert isinstance(data["documentos"], list)

    resp_cat = client.get("/api/documentos?categoria=Normativa")
    assert resp_cat.status_code == 200
    data_cat = resp_cat.get_json()
    assert data_cat["total"] == 1
    assert data_cat["documentos"][0]["id"] == "DOC-001"
