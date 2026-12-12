import json, csv, os

os.makedirs("audit/hf_dataset/data", exist_ok=True)

info = {
  "dataset_name": "CLAIM-survival-audit",
  "features": {
    "paper_id": {"dtype": "string"},
    "arxiv_id": {"dtype": "string"},
    "title": {"dtype": "string"},
    "year": {"dtype": "int32"},
    "venue": {"dtype": "string"},
    "dataset_name": {"dtype": "string"},
    "reported_accuracy": {"dtype": "float32"},
    "reported_n": {"dtype": "int32"},
    "reported_m": {"dtype": "int32", "_type": "Value", "nullable": True},
    "threshold_accuracy": {"dtype": "float32", "_type": "Value", "nullable": True},
    "margin": {"dtype": "float32", "_type": "Value", "nullable": True},
    "claim_verdict": {"dtype": "string"},
    "fail_reason": {"dtype": "string"},
    "controls_for_length": {"dtype": "string"},
    "controls_for_prompt_tics": {"dtype": "string"},
    "tests_ood": {"dtype": "string"},
    "audit_type": {"dtype": "string"},
    "confidence": {"dtype": "string"},
    "notes": {"dtype": "string"}
  },
  "splits": {"train": {"name": "train", "file": "data/audit.jsonl"}},
  "download_size": None, "dataset_size": None
}
with open("audit/hf_dataset/dataset_info.json","w") as f:
    json.dump(info, f, indent=2)

papers = {p["paper_id"]: p for p in csv.DictReader(open("audit/papers.csv"))}
def num(s):
    s=(s or "").strip()
    if s=="" : return None
    v=float(s); return int(v) if v.is_integer() else v

rows=[]
for r in csv.DictReader(open("audit/verdicts.csv")):
    rows.append({
      "paper_id": r["paper_id"], "arxiv_id": r["arxiv_id"], "title": r["title"],
      "year": int(papers[r["paper_id"]]["year"]),
      "venue": papers[r["paper_id"]]["venue"],
      "dataset_name": r["dataset_name"],
      "reported_accuracy": num(r["reported_accuracy"]),
      "reported_n": num(r["reported_n"]),
      "reported_m": num(r["reported_m"]),
      "threshold_accuracy": num(r["threshold_accuracy"]),
      "margin": num(r["margin"]),
      "claim_verdict": r["claim_verdict"], "fail_reason": r["fail_reason"],
      "controls_for_length": r["controls_for_length"],
      "controls_for_prompt_tics": r["controls_for_prompt_tics"],
      "tests_ood": r["tests_ood"], "audit_type": r["audit_type"],
      "confidence": r["confidence"], "notes": r["notes"],
    })
with open("audit/hf_dataset/data/audit.jsonl","w") as f:
    for row in rows: f.write(json.dumps(row)+"\n")
print(len(rows),"jsonl rows")
