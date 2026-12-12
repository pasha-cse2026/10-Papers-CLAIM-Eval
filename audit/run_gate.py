# Phases 4+5: reconstruct (k,n,m) and run the FROZEN CLAIM gate.
# All verdicts come from claim_core v2.6.1 (SHA-256 verified). No reimplementation.
import json, csv, sys
sys.path.insert(0, "claim")
import claim_core as C

assert C.THR == 0.55 and C.ALPHA == 0.05

papers = json.load(open("audit/extracted.json"))

def reconstruct(paper):
    if paper["reported_accuracy"] is None or paper["reported_n"] is None:
        return {"reconstruction_invalid": True, "reason": "missing fields"}
    if paper["class_balance_stated"] == "imbalanced":
        return {"reconstruction_invalid": True,
                "reason": "class imbalance; accuracy x n is invalid for k"}
    if not (0 < paper["reported_accuracy"] < 1):
        return {"reconstruction_invalid": True, "reason": "accuracy out of range"}
    k = round(paper["reported_accuracy"] * paper["reported_n"])
    return {"reconstruction_invalid": False, "k": k, "n": paper["reported_n"],
            "m": paper["reported_m"], "audit_type": "predicted",
            "reconstruction_method": "k = accuracy * n, balanced-class assumption"}

def threshold_accuracy(n, m, alpha=0.05, p0=0.55):
    if m is None:
        return None
    for k in range(0, n + 1):
        if C.clopper_pearson_lcb(k, n, alpha / m) >= p0:
            return k / n
    return 1.0

def gate(paper):
    if paper.get("reconstruction_invalid"):
        return {"claim_verdict": "UNRECONSTRUCTABLE", "fail_reason": paper["reason"]}
    k, n, m = paper["k"], paper["n"], paper["m"]
    if n < C.MIN_CLEAN_N:
        return {"claim_verdict": "FAIL", "fail_reason": "INSUFFICIENT_N",
                "note": f"n={n} < MIN_CLEAN_N={C.MIN_CLEAN_N}"}
    if m is None:
        return {"claim_verdict": "MULTIPLICITY_UNMEASURABLE", "fail_reason": "M_UNSTATED",
                "threshold_accuracy": None,
                "note": "paper does not state number of features tested"}
    alpha_m = C.ALPHA / m
    p_exact = C.exact_binom_pval_composite(k, n, p0=C.THR)
    lcb = C.clopper_pearson_lcb(k, n, alpha_m)
    passes = (lcb >= C.THR) and (p_exact <= alpha_m)
    t_acc = threshold_accuracy(n, m)
    return {"claim_verdict": "PASS" if passes else "FAIL",
            "fail_reason": "NONE" if passes else
                           "MULTIPLICITY" if t_acc and paper["reported_accuracy"] < t_acc
                           else "BELOW_THRESHOLD",
            "k": k, "n": n, "m": m,
            "p_exact": round(p_exact, 6), "lcb": round(lcb, 4),
            "alpha_m": round(alpha_m, 6),
            "threshold_accuracy": round(t_acc, 4) if t_acc else None,
            "margin": round(paper["reported_accuracy"] - t_acc, 4) if t_acc else None}

SPOTCHECKED = {"P04","P06","P09","P10","P19"}
rows=[]
for p in papers:
    r = reconstruct(p)
    p.update(r)
    g = gate(p)
    audit_type = r.get("audit_type", "predicted")  # no measured rows: none re-run locally
    notes = []
    if r.get("reconstruction_invalid"): notes.append("reconstruction invalid: "+r["reason"])
    if g.get("note"): notes.append(g["note"])
    if p["controls_for_length"] in ("no","not_addressed") and g["claim_verdict"]=="PASS":
        notes.append("candidate for length confounding (prediction, not measurement)")
    rows.append({
        "paper_id": p["paper_id"], "arxiv_id": p["arxiv_id"],
        "title": next(x["title"] for x in csv.DictReader(open("audit/papers.csv")) if x["paper_id"]==p["paper_id"]),
        "dataset_name": p["dataset_name"],
        "reported_accuracy": p["reported_accuracy"], "reported_n": p["reported_n"],
        "reported_m": p["reported_m"] if p["reported_m"] is not None else "",
        "reconstructed_k": r.get("k",""), 
        "threshold_accuracy": g.get("threshold_accuracy","") if g.get("threshold_accuracy") is not None else "",
        "margin": g.get("margin","") if g.get("margin") is not None else "",
        "claim_verdict": g["claim_verdict"], "fail_reason": g["fail_reason"],
        "controls_for_length": p["controls_for_length"],
        "controls_for_prompt_tics": p["controls_for_prompt_tics"],
        "tests_ood": p["tests_ood"], "audit_type": audit_type,
        "confidence": "high" if p["paper_id"] in SPOTCHECKED else "medium",
        "notes": "; ".join(notes),
    })

fields=["paper_id","arxiv_id","title","dataset_name","reported_accuracy","reported_n",
        "reported_m","reconstructed_k","threshold_accuracy","margin","claim_verdict",
        "fail_reason","controls_for_length","controls_for_prompt_tics","tests_ood",
        "audit_type","confidence","notes"]
with open("audit/verdicts.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)

from collections import Counter
print(Counter(r["claim_verdict"] for r in rows))
print("done")
