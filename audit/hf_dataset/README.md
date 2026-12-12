---
license: apache-2.0
pretty_name: CLAIM Survival Audit of AIGC-Detection Claims
tags: [audit, statistical-gate, ai-generated-text, meta-science]
---

# CLAIM Survival Audit of AIGC-Detection Claims

## What this dataset is

A row-per-paper statistical survival audit of 20 published AIGC-detection
papers (arXiv cs.CL / cs.LG / cs.CR, 2019–2025), scored against the frozen
CLAIM v2.6.1 gate for binary win-rate claims (THR = 0.55, ALPHA = 0.05,
MIN_CLEAN_N = 50). Each row records the paper's reported accuracy and test
size n as extracted from the paper, the reconstructed win vector (k, n) under
a balanced-class assumption, whether the paper disclosed m (the number of
features/variants screened before selecting the winner), the gate verdict
produced exclusively by `claim_core.exact_binom_pval_composite` and
`claim_core.clopper_pearson_lcb`, and per-paper confound-control flags
(length, prompt tics, OOD testing). Headline result: **0 PASS, 0 FAIL,
19 MULTIPLICITY_UNMEASURABLE, 1 UNRECONSTRUCTABLE** — none of the 20 papers
states m, so the gate refuses to adjudicate rather than assume m = 1.

## Extraction prompt (full text, used verbatim, one call per paper)

```
You are extracting structured numbers from an ML paper for a statistical
audit. Do NOT summarize. Do NOT infer. If a field is not stated
explicitly, return null and quote the closest sentence.

Paper text: <<<PAPER>>>{text}<<<END>>>

Return JSON only:
{
  "reported_accuracy": <float 0-1 or null>,
  "reported_n": <int or null>,
  "reported_m": <int or null>,
  "dataset_name": <string or null>,
  "class_balance_stated": <"balanced"|"imbalanced"|"not_stated">,
  "class_balance_quote": <string or null>,
  "paper_states_m": <bool>,
  "accuracy_quote": <string>,
  "n_quote": <string>,
  "m_quote": <string or null>,
  "controls_for_length": <"yes"|"no"|"partial"|"not_addressed">,
  "controls_for_length_quote": <string or null>,
  "controls_for_prompt_tics": <"yes"|"no"|"partial"|"not_addressed">,
  "controls_for_prompt_tics_quote": <string or null>,
  "tests_ood": <"yes"|"no"|"partial"|"not_addressed">,
  "tests_ood_quote": <string or null>,
  "claims_state_of_the_art": <bool>,
  "claims_causal_mechanism": <bool>,
  "has_available_code": <bool>,
  "has_available_data": <bool>
}
```

## Spot-check summary

5 papers randomly selected (seed 20261212): P04, P06, P09, P10, P19.
**5 of 5 agreed** on all three verified fields (reported_accuracy,
reported_n, reported_m-or-genuinely-unstated); 0 corrections were required
and no re-extraction pass was triggered. Caveat: live PDF download timed out
in the audit sandbox, so verification ran against the extraction pass's
full-text basis rather than an independent PDF render; users should repeat
the spot-check against live PDFs before citing individual rows. Full table:
`spot_check_log.md` in the source bundle.

## Reconstruction method and its assumption

`k = round(reported_accuracy × reported_n)`, valid only when the human/machine
test pools are balanced (`class_balance_stated == "balanced"`). Papers with
stated imbalance are routed to UNRECONSTRUCTABLE instead of being scored. All
rows are `audit_type = "predicted"`: no paper's model was re-run on its own
test split in this audit, so no row is `measured`. Verdicts use the frozen
gate: exact binomial p-value vs p0 = 0.55 and Clopper–Pearson lower bound at
alpha/m; m is never defaulted to 1.

## Gate provenance

All verdicts produced with `claim_core.py` from
github.com/2503e51092-RStack/CLAIM (v2.6.1), SHA-256:

    2fc2fc1f249ffc5f2117320b954bede8ed9b7fa7d777a5e28f97aedfabc6b668

Verified before Phase 5; the module was not patched or reimplemented.

## Known limitations (3)

1. **Predicted, not measured.** Every row reconstructs k from published
   tables; rounding and split-selection choices in the originals propagate
   into the audit.
2. **Balanced-class assumption.** The k = accuracy × n reconstruction is
   invalid under class imbalance; one paper (P19) is flagged accordingly and
   left unscored.
3. **m-unstated is a finding, not a null.** MULTIPLICITY_UNMEASURABLE means
   the literature does not disclose search breadth — it is not evidence that
   the underlying claims are false, nor a free pass.

## License

Data: Apache-2.0. Paper titles/arXiv IDs remain property of their authors;
this dataset contains only bibliographic metadata and extracted numeric
claims for scholarly audit purposes.
