import json, math
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

WEB = Path(__file__).resolve().parents[1] / "web"
M = json.loads((WEB / "model.json").read_text())
NAMES = ["Amount compared with usual", "New device", "Payments in 10 minutes", "Night time", "First payment to this person"]
app = FastAPI(title="UPI Fraud Watch")

class Payment(BaseModel):
    amount: float = Field(gt=0)
    usual_amount: float = Field(gt=0)
    new_device: bool = False
    payments_10min: int = Field(1, ge=1)
    night: bool = False
    new_payee: bool = False

@app.post("/score")
def score(p: Payment):
    x = [math.log(p.amount / p.usual_amount), p.new_device, p.payments_10min, p.night, p.new_payee]
    z = M["bias"] + sum(w * v for w, v in zip(M["weights"], x))
    risk = 1 / (1 + math.exp(-z))
    # contribution of each signal compared with an average genuine payment
    parts = [(n, w * (v - b)) for n, w, v, b in zip(NAMES, M["weights"], x, M["base"])]
    reasons = [n for n, c in sorted(parts, key=lambda a: -a[1]) if c > 0.5][:3]
    return {"risk": round(risk, 4), "flagged": risk >= M["threshold"], "reasons": reasons}

@app.get("/")
def home():
    return FileResponse(WEB / "index.html")
