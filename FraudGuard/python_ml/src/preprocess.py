import re
import pandas as pd

STOPWORDS = {
    "the", "a", "an", "to", "of", "for", "and", "in", "on", "is",
    "your", "my", "with", "from"
}

def clean_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens = [t for t in text.split() if t not in STOPWORDS]
    return " ".join(tokens)

def load_and_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = {"transaction_id", "amount", "narration", "label"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    df["narration_clean"] = df["narration"].map(clean_text)
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    return df
