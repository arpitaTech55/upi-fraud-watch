"""Creates synthetic UPI-style payments, trains the model, saves web/model.json."""
import json, numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, precision_recall_curve
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
N = 60000
y = (rng.random(N) < 0.02).astype(int)          # about 2% fraud
def flag(p_ok, p_bad): return (rng.random(N) < np.where(y, p_bad, p_ok)).astype(float)
ratio = rng.lognormal(np.where(y, 1.4, 0), 0.8)  # amount / user's usual amount
X = np.column_stack([np.log(ratio), flag(.04, .55), 1 + rng.poisson(np.where(y, 2.2, .3)),
                     flag(.08, .40), flag(.15, .70)])
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, stratify=y, random_state=1)
Xtr, Xva, ytr, yva = train_test_split(Xtr, ytr, test_size=.25, stratify=ytr, random_state=1)
m = LogisticRegression(class_weight="balanced", max_iter=1000).fit(Xtr, ytr)
# pick the threshold on validation data (best F1), then report once on test data
p, r, t = precision_recall_curve(yva, m.predict_proba(Xva)[:, 1])
th = float(t[np.argmax(2*p[:-1]*r[:-1] / (p[:-1]+r[:-1]+1e-9))])
pred = m.predict_proba(Xte)[:, 1] >= th
out = dict(weights=m.coef_[0].tolist(), bias=float(m.intercept_[0]), threshold=th,
           base=Xtr[ytr == 0].mean(0).tolist(),
           precision=precision_score(yte, pred), recall=recall_score(yte, pred), test_rows=len(yte))
prob = m.predict_proba(Xte)[:, 1]
# test-set counts at many cut-offs, for the dashboard's threshold control: [tp, fp, fn, tn]
out["curve"] = [[int(((prob >= c/100) & (yte == 1)).sum()), int(((prob >= c/100) & (yte == 0)).sum()),
                 int(((prob < c/100) & (yte == 1)).sum()), int(((prob < c/100) & (yte == 0)).sum())] for c in range(1, 100)]
json.dump(out, open("web/model.json", "w"), indent=2)
print(out)
