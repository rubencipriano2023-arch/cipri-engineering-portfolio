from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_asset_create_update_and_delete():
    payload = {
        "name": "test-api-prod", "asset_type": "API", "owner": "Platform",
        "environment": "production", "internet_facing": True,
        "criticality": 5, "vulnerability_count": 4, "notes": "test asset"
    }
    created = client.post("/api/assets", json=payload)
    assert created.status_code == 201
    asset_id = created.json()["id"]
    assert created.json()["risk_level"] in {"High", "Critical"}

    updated = client.patch(f"/api/assets/{asset_id}", json={"vulnerability_count": 0, "internet_facing": False})
    assert updated.status_code == 200
    assert updated.json()["vulnerability_count"] == 0
    assert updated.json()["internet_facing"] is False
    assert updated.json()["risk_score"] < created.json()["risk_score"]

    deleted = client.delete(f"/api/assets/{asset_id}")
    assert deleted.status_code == 204
    assert client.get(f"/api/assets/{asset_id}").status_code == 404
