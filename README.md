# UPI Fraud Watch

Scores UPI-style payments for fraud risk and shows which signals looked unusual.

## Run it
    pip install -r requirements.txt
    uvicorn api.main:app --reload
Open http://localhost:8000 (demo / demo123, or create a browser-only account). API docs are at /docs.

Retrain: `python ml/train.py && python build.py`. Test: `python -m pytest`.

## Results (synthetic test set)
Precision 79.9%, recall 76.2% on 12000 payments.

## Choices
- Logistic regression: with a linear model, each signal's contribution can be read directly.
- Class weights handle the 2% fraud rate. The threshold is picked on validation data, not test data.

## Limits
- The data is synthetic, so these numbers do not predict real-world performance.
- The login is a browser-only demo and the /score API is open.
- The dashboard scores in the browser with the same weights as the API.
- The dashboard has a review queue, per-payment explanations, CSV scoring, a threshold control and a decision log.
- No Kafka or Redis stream yet. The live feed is simulated.
