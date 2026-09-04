# FraudGuard — AI-Augmented Scam Risk Detection & Analytics Platform

FraudGuard is a portfolio-ready fraud/scam risk detection project combining:
- Rule-based transaction risk scoring
- NLP classification using TF-IDF + Naive Bayes
- Python/FastAPI inference API
- Java transaction-processing engine
- MySQL persistence
- Java/JFreeChart analytics dashboard

> Note: The LLM/chatbot component is intentionally excluded because it is maintained separately.

## Architecture

Transaction records → preprocessing → rule engine + NLP classifier → risk score → FastAPI / Java integration → MySQL → analytics dashboard

## Project structure

- `python_ml/` — NLP training, preprocessing and FastAPI inference API
- `java_engine/` — Java batch transaction processor
- `dashboard/` — Java Swing/JFreeChart analytics dashboard
- `sql/` — MySQL schema and sample data
- `docs/` — project documentation

## Python setup

```bash
cd python_ml
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
python src/train_model.py
uvicorn src.api:app --reload
```

API:
- `GET /health`
- `POST /predict`

Example request:
```json
{
  "transaction_id": "TX10001",
  "amount": 75000,
  "narration": "URGENT VERIFY ACCOUNT CLICK LINK"
}
```

## Java engine

The Java module demonstrates high-volume transaction processing and combines rule-based scoring with an HTTP call to the Python NLP API.

## Dashboard

The dashboard is designed as a simple real-time analytics GUI using Swing + JFreeChart + JDBC.

## Important portfolio note

The sample dataset is synthetic. The reported 82% precision and 35% improvement should only be claimed when reproduced on the actual evaluation dataset and experiment setup.
