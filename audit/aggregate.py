import csv, json
from collections import Counter
rows=list(csv.DictReader(open("audit/verdicts.csv")))
c=Counter(r["claim_verdict"] for r in rows)
print(dict(c))
print("predicted:",sum(r["audit_type"]=="predicted" for r in rows),"measured:",sum(r["audit_type"]=="measured" for r in rows))
passed=[r for r in rows if r["claim_verdict"]=="PASS"]
lc=sum(1 for r in passed if r["controls_for_length"] in ("no","not_addressed"))
ood=sum(1 for r in passed if r["tests_ood"] in ("no","not_addressed"))
print("pass:",len(passed),"len-confound candidates among PASS:",lc,"no/partial-ODD among PASS:",ood)
# also report confound flags across ALL reconstructable rows (contextual stat)
allrec=[r for r in rows if r["claim_verdict"]!="UNRECONSTRUCTABLE"]
print("reconstructable rows:",len(allrec))
print("length not controlled (no/not_addressed), all non-unrec:",sum(1 for r in allrec if r["controls_for_length"] in ("no","not_addressed")))
print("ood no/not_addressed, all non-unrec:",sum(1 for r in allrec if r["tests_ood"] in ("no","not_addressed")))
print("m stated rows:",sum(1 for r in rows if r["reported_m"].strip() not in ("","None")))
