"""Synthetic demo: turn a weekly test log into a checked summary. Standard library only."""
import csv, sys, re
from collections import Counter, defaultdict

src = sys.argv[1] if len(sys.argv) > 1 else "weekly_test_log.csv"
rows = list(csv.DictReader(open(src, newline="")))
flags, seen = [], Counter(r["unit_id"] for r in rows)
stats = defaultdict(lambda: {"tested": 0, "pass": 0, "fail": 0})
for n, r in enumerate(rows, start=2):  # line 1 is the header
    res = r["result"].strip().upper()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["date"]):
        flags.append(f"row {n}: date '{r['date']}' not in YYYY-MM-DD")
    if not r["tester"].strip():
        flags.append(f"row {n}: tester missing")
    if res not in ("PASS", "FAIL"):
        flags.append(f"row {n}: result missing or invalid")
    elif r["result"] != res:
        flags.append(f"row {n}: result '{r['result']}' normalised to {res}")
    if seen[r["unit_id"]] > 1:
        flags.append(f"row {n}: unit {r['unit_id']} appears {seen[r['unit_id']]} times")
    s = stats[r["line"]]; s["tested"] += 1
    if res == "PASS": s["pass"] += 1
    if res == "FAIL": s["fail"] += 1
print("line,tested,pass,fail,pass_rate")
for line in sorted(stats):
    s = stats[line]; print(f"{line},{s['tested']},{s['pass']},{s['fail']},{100*s['pass']/s['tested']:.0f}%")
print(f"\n{len(flags)} checks flagged:")
for f in flags: print(" -", f)
