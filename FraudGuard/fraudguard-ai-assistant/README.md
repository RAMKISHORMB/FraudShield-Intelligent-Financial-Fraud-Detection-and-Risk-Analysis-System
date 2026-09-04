# FraudGuard AI Assistant

An LLM-powered natural-language layer on top of a rule-based + NLP fraud
detection engine. Analysts can ask plain-English questions about flagged
transactions instead of manually digging through logs.

## Why this exists

The base FraudGuard engine flags transactions using a rule-based risk score
and an NLP classifier on transaction narrations. This assistant sits on top
of that output and lets a user ask things like:

- "Why was TXN10234 flagged?"
- "Summarize today's high-risk transactions"
- "Which flagged transactions mention investment returns?"

It answers using **retrieval-augmented generation**: relevant transaction
records are pulled from the data and injected directly into the prompt, so
the model only reasons over real data instead of guessing.

## Tech stack

- **Python 3.10+**
- **FastAPI** — REST API layer
- **OpenAI API** (`gpt-4o-mini` by default) — LLM reasoning + natural language answers
- **Prompt engineering** — grounded system/user prompts to prevent hallucination

## Setup

```bash
git clone https://github.com/<your-username>/fraudguard-ai-assistant.git
cd fraudguard-ai-assistant
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

export OPENAI_API_KEY=your_api_key_here   # Windows: set OPENAI_API_KEY=...

uvicorn app:app --reload
```

Visit `http://127.0.0.1:8000/docs` for the interactive API explorer.

## Example usage

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Why was this transaction flagged?", "transaction_id": "TXN10234"}'
```

Response:
```json
{
  "answer": "TXN10234 was flagged with a risk score of 0.91 due to three factors: a high transaction amount (₹52,000), a new/unrecognized merchant, and rapid transaction velocity (5-minute window). The NLP classifier also flagged the narration for containing urgency language commonly associated with scam transfers.",
  "grounded_on": ["TXN10234"]
}
```

## Project structure

```
fraudguard-ai-assistant/
├── app.py                       # FastAPI app + LLM integration
├── data/flagged_transactions.json  # Sample risk engine output
├── requirements.txt
└── README.md
```

## Notes

- `data/flagged_transactions.json` is sample data standing in for the real
  risk engine's output — swap in a live data source (DB/API) in production.
- Temperature is kept low (0.2) to favor factual, grounded answers over
  creative ones, appropriate for a fraud-analysis context.
