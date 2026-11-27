# Evaluation plan

The included tests verify basic behavior, not real-world recommendation quality.

1. Create at least 50 candidate-query/job pairs.
2. Have reviewers label relevance (1/0).
3. Compare retrieval/ranking with labels.
4. Report Precision@5, Recall@5 and NDCG@5.
5. Track latency, error rate and empty-result rate.
6. Review false positives and false negatives before changing weights.

Never describe heuristic match scores as hiring probabilities.
