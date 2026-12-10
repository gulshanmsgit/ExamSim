"""Combine hand tallies (gk_tally.tsv, kec_tally.tsv) and script tallies of new papers (gk_new.tsv, kec_new.tsv)
into one summary: average questions per 100 for each area, min-max, and number of papers.
Usage: python -I report.py"""
import csv
from pathlib import Path

NAMES = {"SCI": "General science", "CA": "Current affairs", "MA": "Mental ability / SSLC maths", "HIS": "Indian history",
         "GEO": "Geography", "POL": "Constitution & public admin", "RD": "Rural dev / Panchayat Raj / co-ops",
         "KHIS": "Karnataka history & culture", "ECO": "Indian economy", "ENV": "Environment", "KECO": "Karnataka economy",
         "SOC": "Society / social science", "LR": "Land reforms & social change", "ST": "S&T in governance", "UNK": "unreadable"}


def load(name):
    p = Path(name)
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")) if p.exists() else []


def summary(rows, keys, label):
    print(f"\n== {label}: {len(rows)} papers ==")
    for k in sorted(keys, key=lambda k: -sum(int(r[k]) for r in rows)):
        v = [int(r[k]) for r in rows]
        print(f"{NAMES.get(k, k):38} avg {sum(v)/len(v):5.1f}   range {min(v)}-{max(v)}")


gk = load("gk_tally.tsv") + load("gk_new.tsv")
summary(gk, [k for k in gk[0] if k != "paper"], "Paper 1 GK")
kh = load("kec_tally.tsv")
summary(kh, [k for k in kh[0] if k not in ("paper", "KAN")], "Paper 2 KEC (hand-tagged)")
kn = load("kec_new.tsv")
if kn:
    summary(kn, [k for k in kn[0] if k not in ("paper", "KAN")], "Paper 2 KEC (script, new papers)")
