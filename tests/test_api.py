from fastapi.testclient import TestClient
from api.main import app
c = TestClient(app)

def test_risky_payment_is_flagged():
    r = c.post("/score", json={"amount": 20000, "usual_amount": 500, "new_device": True, "payments_10min": 5, "new_payee": True}).json()
    assert r["flagged"] and r["reasons"]

def test_normal_payment_passes():
    assert not c.post("/score", json={"amount": 500, "usual_amount": 500}).json()["flagged"]

def test_bad_amount_rejected():
    assert c.post("/score", json={"amount": 0, "usual_amount": 500}).status_code == 422
