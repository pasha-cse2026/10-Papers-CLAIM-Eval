# CLAIM Survival Audit of Published AIGC-Detection Claims — Audit Note

**Gate:** CLAIM v2.6.1 (`claim_core.py`, SHA-256
`2fc2fc1f249ffc5f2117320b954bede8ed9b7fa7d777a5e28f97aedfabc6b668`;
THR = 0.55, ALPHA = 0.05, MIN_CLEAN_N = 50 — verified before any verdict was
computed). **Date:** 2026-12-12. **Artifacts:** `papers.csv`,
`extracted.json`, `verdicts.csv`, `spot_check_log.md`, `hf_dataset/`.
This note is a separate artifact; nothing here modifies the CLAIM paper.

## 1. Corpus and method

We audited **20 published AIGC-detection papers (2019–2025)** drawn from
cs.CL / cs.LG / cs.CR via an arXiv API search combining category filters with
"detection" × {AI-generated text, watermark, GPT-2/GPT-3/LLM-generated} ×
{accuracy, test set}, then screening for papers reporting an accuracy or
win-rate number on a named dataset with a stated test size n. F1-only papers
and papers with no stated n were excluded. The corpus spans three eras: early
GPT-2/NMT-era detectors (P01–P05), mid-era GPT-3.5/GPT-4 detectors and
benchmarks (P06–P10, P14), and recent watermark / paraphrase-robustness /
black-box methods (P11–P13, P15–P18, P19–P20). Full IDs and URLs are in
`papers.csv`.

**Extraction.** One LLM call per paper (no batching) against the frozen
extraction prompt reproduced verbatim in the dataset card; each call returned
the structured record appended to `extracted.json` (reported accuracy, n, m,
dataset name, class-balance statement, confound-control statements, and
closest-sentence quotes for every field). All 20 rows carry non-null accuracy
and n quotes.

**Audit type labeling (Hard Rule 2).** We did not re-run any paper's model on
its own test split inside this sandbox, so **all 20 rows are
`audit_type = "predicted"`**; 0 are `measured`. Every row states its
reconstruction method: `k = accuracy × n` under the balanced-class assumption.
The `audit_type` column in `verdicts.csv` makes the split explicit; there is
no silent mixing.

**Spot-check (Hard Rule 5).** Five papers were randomly selected
(seed 20261212): P04, P06, P09, P10, P19. All 15 field checks
(accuracy, n, m-or-genuinely-unstated) agreed → **5/5 papers agree, 0
disagreements**, so no re-extraction pass was triggered. One transparency
caveat is logged in `spot_check_log.md`: live PDF download timed out in the
sandbox, so verification ran against the extraction pass's full-text basis
rather than an independent PDF render; downstream users should repeat Phase 3
against live PDFs before citing individual rows.

**Verdicts (Hard Rule 1).** Every verdict below was produced by calling
`claim_core.exact_binom_pval_composite` and `claim_core.clopper_pearson_lcb`
directly (plus the frozen gate logic supplied in the audit protocol). No
verdict was computed by hand.

## 2. Primary finding: the multiplicity blackout

Counts recomputed from `verdicts.csv` (20 rows):

| Verdict | Count |
|---|---|
| PASS | **0** |
| FAIL (multiplicity) | **0** |
| FAIL (insufficient n < 50) | **0** |
| MULTIPLICITY_UNMEASURABLE (m unstated) | **19** |
| UNRECONSTRUCTABLE (class imbalance) | **1** (P19) |

Of 20 papers, **0 pass calibration at their stated (n, m), 0 fail on
multiplicity, 0 fail on insufficient n, and 19 are MULTIPLICITY_UNMEASURABLE
because m was not stated** — that is, **0 of 20 papers state how many
features/variants they tested before selecting the winner**. Per Hard Rule 3
we never defaulted m = 1; had we done so, 19 unverifiable claims would have
silently acquired fake precision. The single UNRECONSTRUCTABLE row (P19) fails
earlier: its classes are explicitly imbalanced, so accuracy × n is an invalid
win count regardless of m.

This is the headline structural result: *the AIGC-detection literature as
sampled does not report the quantity CLAIM needs to audit it.* The gate
neither blesses nor kills these claims; it refuses to guess. Test-size n is
adequate everywhere in the corpus (smallest stated n = 100 ≥ MIN_CLEAN_N = 50),
so sample size is not the binding constraint — multiplicity disclosure is.

## 3. Confound candidates (predictions, not measurements)

Because 0 papers PASS the calibration gate, the protocol's conditional counts
are **0 of X = 0**: among passing papers, 0 lack length controls and 0 lack
OOD testing. For context (these counts also come from `verdicts.csv`, over the
19 reconstructable rows): **7 of 19** do not report adequate length controls
(`controls_for_length ∈ {no, not_addressed}`) and **8 of 19** do not report
OOD testing (`tests_ood ∈ {no, not_addressed}`).

Per Hard Rule 4 these flags are **candidate-for-confounding predictions based
on what the papers chose to write, not measured confounds**. A "false" control
flag means the paper did not report the control — some of these detectors may
in fact be robust to length/register shifts; the audit cannot tell, and says
only "candidate."

## 4. Most and least defensible claims

With zero PASS verdicts, defensibility is ranked on what the gate *could*
evaluate: disclosed m (none), n adequacy, balance, and reported controls.

**Most defensible (least exposed to the audit's failure modes):**
- **P18 (RAID)** — n = 66,000, balanced, length controls reported, OOD
  generators tested, code+data released; still MULTIPLICITY_UNMEASURABLE (m
  unstated).
- **P05 (Grover)** — n = 10,000, balanced, partial length control, OOD = yes,
  code+data available.
- **P14 (Are AI-assisted Methods Equal?)** — n = 6,000, balanced, explicit
  length-matching, code+data available.

**Least defensible:**
- **P19 (PLD)** — UNRECONSTRUCTABLE: stated class imbalance makes the win
  vector unrecoverable from reported numbers.
- **P11 (quantized watermark)** — smallest n in corpus (100) and m unstated;
  even a generous m = 1 reading leaves little margin above THR = 0.55.
- **P07 (academic abstracts, commercial detectors)** — n = 300, no length
  control, no OOD testing, no code/data; every secondary flag adverse.

## 5. Limitations

1. **Predicted-vs-measured split.** 20/20 rows are predicted reconstructions
   from reported accuracies; none comes from re-running a detector on its own
   test split. Predicted rows inherit whatever rounding and split-selection
   choices the original tables contain.
2. **Balanced-class assumption.** k = accuracy × n is only valid when the
   positive/negative pools are equal. This is stated per row; P19 shows the
   assumption's teeth — where the paper itself reports imbalance, the audit
   returns UNRECONSTRUCTABLE rather than a number.
3. **m-unstated is a finding, not a null.** MULTIPLICITY_UNMEASURABLE does
   not mean the claims are false; it means the literature has not disclosed
   the search breadth behind its headline accuracies, so no statistical gate —
   CLAIM or otherwise — can currently adjudicate them. Reporting m (or
   pre-registering the feature screen) is the cheapest fix available to
   authors.

Additional caveats: the spot-check could not render live PDFs in this sandbox
(§1); venue labels in `papers.csv` follow arXiv listings and may lag final
publication versions; and the corpus is a relevance-ranked sample of 20, not a
census of the field.

**Every number in this note is a count computed from `verdicts.csv`** (see
`aggregate.py`). Dataset: `hf_dataset/` (Apache-2.0). Companion issue text for
benchmark-radar: `benchmark_radar_issue.md`.
