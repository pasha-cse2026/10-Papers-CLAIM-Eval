# Title

Public audit of 20 AIGC-detection benchmark claims — candidate source for the deeper audit layer?

# Body

I have run CLAIM v2.6.1 (a pre-registered gate for paired binary win-rate
claims) against the reported numbers of 20 published AIGC-detection papers
from 2019–2025 (arXiv cs.CL / cs.LG / cs.CR; early GPT-2-era detectors through
recent watermark, paraphrase-robustness, and black-box methods).

Dataset: https://huggingface.co/datasets/{your-username}/CLAIM-survival-audit

Finding summary (counts computed from `verdicts.csv`, every verdict produced
by `claim_core.exact_binom_pval_composite` + `clopper_pearson_lcb`; SHA-256
of the frozen gate verified):

- **0** of 20 papers pass CLAIM's calibration gate at their stated m and n
- **0** fail on multiplicity (reported accuracy below alpha/m threshold)
- **0** pass calibration but lack length controls or OOD testing (vacuous: no
  passing rows); for context, among the 19 reconstructable rows, **7** do not
  report adequate length controls and **8** do not report OOD testing — these
  are *predicted* confound candidates from what papers state, not measured
  confounds
- **19** are MULTIPLICITY_UNMEASURABLE because the paper never states how many
  features/variants were screened before selecting the winner; **1** is
  UNRECONSTRUCTABLE due to stated class imbalance
- **0** were measured (code re-run on the paper's own test split), **20**
  predicted (reconstructed as k = accuracy × n under a balanced-class
  assumption)

The headline result is structural rather than adversarial: the sampled
literature does not currently disclose the one quantity (m) that any
multiplicity-aware gate needs, so claims neither survive nor die — they are
unadjudicable. That seems exactly the kind of signal an independent-audit
layer is meant to surface next to benchmark scores.

Reading your README's planned "deeper audit layer" (linking independent
audits to the benchmark scores they examine — including RAID and TestGen,
which appear in this corpus), would this dataset be a candidate source for
the benchmarks it covers?

This is not a request to register it as a benchmark. It is a request to ask
whether the audit is the kind of source the planned layer is designed to
surface.
