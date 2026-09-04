from pathlib import Path
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field
from preprocess import clean_text
from risk_rules import rule_score

BASE = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE / "models" / "fraud_nlp.joblib"

app = FastAPI(title="FraudGuard NLP Risk API", version="1.0.0")
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

class Transaction(BaseModel):
    transaction_id: str
    amount: float = Field(ge=0)
    narration: str

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}

@app.post("/predict")
def predict(tx: Transaction):
    cleaned = clean_text(tx.narration)
    rule = rule_score(tx.amount, tx.narration)

    if model is not None:
        probabilities = model.predict_proba([cleaned])[0]
        classes = list(model.classes_)
        fraud_index = classes.index(1) if 1 in classes else 0
        nlp = float(probabilities[fraud_index])
    else:
        nlp = 0.0

    combined = min(1.0, 0.45 * rule + 0.55 * nlp)
    risk = "HIGH" if combined >= 0.70 else "MEDIUM" if combined >= 0.40 else "LOW"

    return {
        "transaction_id": tx.transaction_id,
        "rule_score": round(rule, 4),
        "nlp_probability": round(nlp, 4),
        "risk_score": round(combined, 4),
        "risk_level": risk,
    }
