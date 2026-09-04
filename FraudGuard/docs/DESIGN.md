# Design Notes

## Risk scoring

FraudGuard combines two signals:

1. Rule score — transaction amount + suspicious narration indicators.
2. NLP probability — TF-IDF features classified with Multinomial Naive Bayes.

The combined score is weighted toward the learned NLP signal.

## Evaluation

Use a held-out test set and report:
- precision
- recall
- F1-score
- confusion matrix

Do not use portfolio metrics unless they are reproduced from the actual experiment.
