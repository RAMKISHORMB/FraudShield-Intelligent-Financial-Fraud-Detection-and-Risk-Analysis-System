package com.fraudguard;

import java.util.Set;

public final class RiskRules {
    private static final Set<String> KEYWORDS = Set.of(
        "urgent", "verify", "verification", "otp", "password",
        "blocked", "click", "link", "refund", "prize", "lottery",
        "crypto", "wallet", "kyc", "suspended"
    );

    private RiskRules() {}

    public static double score(double amount, String narration) {
        double score = 0.0;
        String text = narration == null ? "" : narration.toLowerCase();

        if (amount >= 50000) score += 0.25;
        else if (amount >= 20000) score += 0.12;

        int hits = 0;
        for (String word : KEYWORDS) {
            if (text.contains(word)) hits++;
        }

        score += Math.min(hits * 0.10, 0.50);

        if (text.contains("http") || text.contains("www.")) score += 0.20;

        return Math.min(score, 1.0);
    }
}
