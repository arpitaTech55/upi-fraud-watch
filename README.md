# UPI Fraud Watch

Scores UPI-style payments for fraud risk and shows why each one looks unusual, so an analyst can block it or mark it safe.

**Live demo:** https://arpitatech55.github.io/upi-fraud-watch/
Sign in with `demo` / `demo123`.

## Features
- Review queue with a simulated payment feed
- Per-payment breakdown of what raised or lowered the risk
- Single payment and CSV scoring
- Adjustable alert threshold with precision and recall
- Decision log, light and dark mode

## Tech stack
Python, scikit-learn, FastAPI, HTML, CSS, JavaScript

## Model
Logistic regression on 60,000 synthetic payments, about 2% of them fraud. Class weights handle the imbalance, and the threshold is chosen on validation data.

On 12,000 unseen test payments:

| Precision | Recall |
|---|---|
| 79.9% | 76.2% |

## Run locally
```bash
pip install -r requirements.txt
uvicorn api.main:app --reload
```
Open http://localhost:8000. API docs are at http://localhost:8000/docs.

## Test and retrain
```bash
python -m pytest
python ml/train.py
python build.py
```

## Limitations
- All data is synthetic, so the results do not predict real-world performance.
- Sign-in runs in the browser and is not real security. The API has no authentication.
- The live demo scores payments in the browser. The API is not hosted online.
- The payment feed is simulated, with no message queue.
