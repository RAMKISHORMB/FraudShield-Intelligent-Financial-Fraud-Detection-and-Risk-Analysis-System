"""
FraudGuard AI Assistant
------------------------
A lightweight LLM layer on top of a rule-based + NLP fraud detection engine.
Lets an analyst ask natural-language questions about flagged transactions
("Why was TXN10234 flagged?", "Summarize today's high-risk activity")
and get grounded, explainable answers -- instead of manually reading logs.

Core idea (Retrieval-Augmented Generation, kept intentionally simple):
1. Load flagged transaction data (output of the existing risk engine).
2. Given a user question, retrieve the relevant transaction record(s).
3. Build a prompt that grounds the LLM's answer strictly in that data.
4. Call the LLM and return an explainable, human-readable response.

This avoids hallucination by never asking the model to "know" transaction
data from training -- it only reasons over what's retrieved and injected
into the prompt.
"""

import json
import os
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI

DATA_PATH = Path(__file__).parent / "data" / "flagged_transactions.json"
MODEL_NAME = os.getenv("FRAUDGUARD_MODEL", "gpt-4o-mini")

app = FastAPI(title="FraudGuard AI Assistant")
client = OpenAI()  # reads OPENAI_API_KEY from environment


def load_transactions() -> list[dict]:
    with open(DATA_PATH, "r") as f:
        return json.load(f)


def find_transaction(txn_id: str, transactions: list[dict]) -> Optional[dict]:
    return next((t for t in transactions if t["id"].lower() == txn_id.lower()), None)


def build_system_prompt() -> str:
    return (
        "You are FraudGuard Assistant, an analyst-facing tool for a fraud "
        "detection platform. You explain why transactions were flagged using "
        "ONLY the transaction data provided in the prompt. "
        "Never invent transaction details that are not given to you. "
        "If a transaction ID is not found in the provided data, say so clearly. "
        "Keep answers concise, factual, and written for a fraud analyst audience."
    )


def build_user_prompt(question: str, context_transactions: list[dict]) -> str:
    context_json = json.dumps(context_transactions, indent=2)
    return (
        f"Flagged transaction data:\n{context_json}\n\n"
        f"Analyst question: {question}\n\n"
        "Answer using only the data above."
    )


class AskRequest(BaseModel):
    question: str
    transaction_id: Optional[str] = None  # optional: scope the answer to one txn


class AskResponse(BaseModel):
    answer: str
    grounded_on: list[str]  # which transaction IDs were used as context


@app.get("/transactions")
def list_transactions():
    """Return all currently flagged transactions from the risk engine output."""
    return load_transactions()


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    """
    Natural-language Q&A over flagged transactions.
    Example: {"question": "Why was this flagged?", "transaction_id": "TXN10234"}
    Example: {"question": "Summarize all high-risk transactions today"}
    """
    transactions = load_transactions()

    if request.transaction_id:
        txn = find_transaction(request.transaction_id, transactions)
        if not txn:
            raise HTTPException(status_code=404, detail="Transaction ID not found")
        context = [txn]
    else:
        # No specific ID given -> ground the answer on all high-risk transactions
        context = [t for t in transactions if t["risk_score"] >= 0.5]

    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": build_system_prompt()},
            {"role": "user", "content": build_user_prompt(request.question, context)},
        ],
        temperature=0.2,  # low temperature: favor factual, grounded answers
    )

    answer = completion.choices[0].message.content
    return AskResponse(answer=answer, grounded_on=[t["id"] for t in context])


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL_NAME}
