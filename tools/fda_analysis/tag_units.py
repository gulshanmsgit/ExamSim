"""Tag watermarked KEA papers (2026 Sep-Oct) whose question numbers are partly hidden by the margin text.
Question units come from extract_q2.units (split at each option-(4) line); only readable English units are tagged,
in paper order (so tag_gk's block smoothing still works), and counts are scaled to 100 questions.
  GK  papers: python -I tag_units.py gk  out.tsv paper.txt ...
  KEC papers: python -I tag_units.py kec out.tsv paper.txt ...   (Kannada fixed at 35; English/computer split by keywords)
The 'read' column says how many questions were readable (coverage)."""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import extract_q2
from tag_gk import CATS, score, label
from tag_kec import ENG, COMP

COMP_HINT = re.compile(r"computer|ctrl|excel|msword|ms-|powerpoint|slide|internet|e-?mail|binary|byte|cpu|\bram\b|\brom\b|software|hardware"
                       r"|virus|network|keyboard|mouse|printer|operating|windows|linux|browser|url|html|database|spreadsheet|memory"
                       r"|storage|modem|router|cyber|password|shortcut|monitor|scanner|supercomputer|cmos|cloud|erp|unicode|micr")
ENGLISH = ["the", "following", "which", "correct", "statement", "select", "choose", "answer", "given", "among", "match",
           "what", "with", "from", "is", "are", "of", "and", "in", "to"]


def is_english(t):
    low = t.lower()
    return sum(w in low for w in ENGLISH) >= 6


JUNK = re.compile(r"Karnataka|Examinations?|Authorit\w*|NHK\w*|3-S\.\d|xaminations|arnataka")


def readable(path):
    out = []
    for u in extract_q2.units(path):
        t = JUNK.sub(" ", " ".join(u))
        t = re.sub(r"^\s*\d{1,3}\s*[.,]\s*", "", t)
        if extract_q2.ascii_ratio(t) >= 0.85 and len(re.sub(r"[^A-Za-z]", "", t)) >= 25 and is_english(t):
            out.append(t)
    return out


def gk(path):
    qs = readable(path)
    labs = [label(score(t)) for t in qs]
    tags = [l[0] for l in labs]
    for i, t in enumerate(tags):                       # untagged -> previous tag (block order)
        if t is None:
            tags[i] = next((tags[j] for j in range(i - 1, -1, -1) if tags[j]), "UNK")
    sm = list(tags)
    for i in range(1, len(tags) - 1):                  # isolated weak label inside a block
        if tags[i - 1] == tags[i + 1] != tags[i] and labs[i][1] <= 1:
            sm[i] = tags[i - 1]
    cnt = {c: 0 for c in CATS + ["UNK"]}
    for t in sm:
        cnt[t] += 1
    k = max(1, len(qs))
    return {c: round(v * 100 / k) for c, v in cnt.items()}, len(qs)


def kec(path):
    qs = [re.sub(r"\s+", "", t.lower()) for t in readable(path)]
    cnt = {}
    for t in qs:
        rules, other = (COMP, "C_other") if COMP_HINT.search(t) else (ENG, "E_other")
        lab = next((n for n, rx in rules if re.search(rx, t)), other)
        cnt[lab] = cnt.get(lab, 0) + 1
    k = max(1, len(qs))
    res = {c: round(v * 65 / k) for c, v in cnt.items()}   # 65 = English 35 + Computer 30
    res["KAN"] = 35
    return res, len(qs)


if __name__ == "__main__":
    mode, dest, papers = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
    if mode == "gk":
        cols = CATS + ["UNK"]
        fn = gk
    else:
        cols = ["KAN"] + [n for n, _ in ENG] + ["E_other"] + [n for n, _ in COMP] + ["C_other"]
        fn = kec
    rows = []
    for p in papers:
        r, n = fn(p)
        rows.append([Path(p).stem] + [r.get(c, 0) for c in cols] + [n])
    with open(dest, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["paper"] + cols + ["read"]); w.writerows(rows)
    print("\t".join(["paper"] + cols + ["read"]))
    for r in rows:
        print("\t".join(map(str, r)))
