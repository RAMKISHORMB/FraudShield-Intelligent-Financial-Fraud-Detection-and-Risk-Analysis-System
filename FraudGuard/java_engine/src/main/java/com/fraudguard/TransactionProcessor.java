package com.fraudguard;

import java.util.List;
import java.util.stream.IntStream;

public class TransactionProcessor {
    public record Transaction(String id, double amount, String narration) {}

    public record Result(String id, double ruleScore, String riskLevel) {}

    public static Result process(Transaction tx) {
        double score = RiskRules.score(tx.amount(), tx.narration());
        String level = score >= 0.70 ? "HIGH" : score >= 0.40 ? "MEDIUM" : "LOW";
        return new Result(tx.id(), score, level);
    }

    public static void main(String[] args) {
        var transactions = List.of(
            new Transaction("TX10001", 85000, "URGENT VERIFY ACCOUNT OTP CLICK LINK"),
            new Transaction("TX10002", 1200, "GROCERY STORE PURCHASE"),
            new Transaction("TX10003", 65000, "KYC UPDATE REQUIRED CLICK LINK")
        );

        var results = transactions.parallelStream()
            .map(TransactionProcessor::process)
            .toList();

        results.forEach(r -> System.out.printf(
            "%s | score=%.3f | %s%n", r.id(), r.ruleScore(), r.riskLevel()
        ));

        System.out.println("Processed: " + results.size());
    }
}
