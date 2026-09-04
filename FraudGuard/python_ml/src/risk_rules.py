KEYWORDS = {
    "urgent", "verify", "verification", "otp", "password", "blocked",
    "click", "link", "refund", "prize", "lottery", "crypto", "wallet",
    "fee", "kyc", "suspended"
}

def rule_score(amount: float, narration: str) -> float:
    score = 0.0
    text = str(narration).lower()

    if amount >= 50000:
        score += 0.25
    elif amount >= 20000:
        score += 0.12

    hits = sum(1 for word in KEYWORDS if word in text)
    score += min(hits * 0.10, 0.50)

    if "http" in text or "www." in text:
        score += 0.20

    return min(score, 1.0)
