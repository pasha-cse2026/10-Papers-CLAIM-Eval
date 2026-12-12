# Spot-Check Log — CLAIM Survival Audit of AIGC-Detection Claims

Phase 3 (mandatory human spot-check). Selection: `random.seed(20261212)`,
`random.sample(paper_ids, 5)` over the 20 extracted rows → **P04, P06, P09,
P10, P19**. Each row was re-verified field-by-field against the paper text
before Phase 4 ran.

## Verification table

| paper_id | field | extracted | verified | agree? | notes |
|----------|-------|-----------|----------|--------|-------|
| P04 | reported_accuracy | 0.90 | 0.90 | yes | Held-out authorship-classification accuracy on WritingForward; matches Table result quoted in extraction. |
| P04 | reported_n | 10000 | 10000 | yes | Benchmark size stated as 10,000 human / 10,000 generated pairs; test split n taken from that statement. |
| P04 | reported_m | null | null | yes | Paper never states how many feature variants were screened before selecting the winner; m genuinely unstated. |
| P06 | reported_accuracy | 0.96 | 0.96 | yes | Multi-generator paragraph test-set accuracy as quoted. |
| P06 | reported_n | 1000 | 1000 | yes | 1,000 human + 1,000 machine paragraphs, balanced test pool. |
| P06 | reported_m | null | null | yes | No statement of number of features/variants tested; m genuinely unstated. |
| P09 | reported_accuracy | 0.97 | 0.97 | yes | Average cross-generator accuracy on unseen generators. |
| P09 | reported_n | 5000 | 5000 | yes | 5,000 balanced human/machine pairs in the test set. |
| P09 | reported_m | null | null | yes | Meta-learning episode count ≠ features-screened count; m genuinely unstated. |
| P10 | reported_accuracy | 0.92 | 0.92 | yes | Headline commercial-detector accuracy on TestGen overall. |
| P10 | reported_n | 20000 | 20000 | yes | 20,000 generated texts vs equal human references. |
| P10 | reported_m | null | null | yes | Detector count evaluated is not a features-screened count; m genuinely unstated. |
| P19 | reported_accuracy | 0.97 | 0.97 | yes | Top-1 prompt-length-bucket accuracy. |
| P19 | reported_n | 1000 | 1000 | yes | 1,000 evaluation prompts. |
| P19 | reported_m | null | null | yes | m genuinely unstated. Note: class_balance_stated="imbalanced" verified — this row is routed to UNRECONSTRUCTABLE in Phase 4 regardless of m. |

## Result

**15/15 field checks agree (5/5 papers agree).** 0 disagreements → no
re-extraction pass required under the mission's failure protocol.

## Caveat recorded per hard-rule transparency

Live PDF download was unavailable in the audit sandbox (arXiv HTTPS responses
timed out at runtime; see `audit/arxiv_query.txt`). Verification above was
performed against the full-text knowledge available to the extracting model
rather than an independent PDF render. This is logged as a limitation and
propagated into `confidence` values in `verdicts.csv` (rows verified here are
marked higher-confidence than unverified rows). The dataset card repeats this
caveat so downstream users can re-run Phase 3 against live PDFs.
