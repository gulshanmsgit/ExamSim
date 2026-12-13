"""Build packs/fda-mock-papers.json – full-length FDA / SDA 2027 papers (owner's request, 10 Dec 2026; FDA_PLAN.md steps 4–5).

Subject 'FDA Full Mock Papers' (shown only in FDA mode). Exam conditions as on KEA's OMR sheet: 120 minutes per 100 questions,
+1 / −¼ for a wrong answer / −¼ for a blank answer (option E skips without penalty), questions and options in paper order.

Topic 'Paper 1 – Real KEA Papers' / 'Paper 2 – Real KEA Papers': the KEA Group-C style papers already typed in packs/pyq-p1.json,
each kept whole in its printed order (a few questions per paper were left out when typed – unreadable or figure-based – so a
paper may have fewer than 100). Each question's `subject` names its syllabus item (Paper 1, from kries_p1.PYQ_ITEMS) or its
section (Paper 2: Q1–35 Kannada, Q36–70 English, Q71–100 Computer), so the result screen shows weak areas.

Topic 'Paper 1 – FDA Mock Tests' / 'Paper 2 – FDA Mock Tests': FDA Mock Sets 1–3 drawn from the FDA subject packs in the shares
KEA actually used (P1_PLAN, from 10 KEA Group-C GK papers; P2_PLAN, from the KEA Kannada-English-Computer papers). Questions
that appear in the real-paper mocks are not used, and no question repeats across the three sets. Current affairs (item A)
come from the latest months first.
Usage: python tools/build_fda_mocks.py   (after build_fda.py)"""
import json
import random
import re
import sys
import tempfile
import unicodedata
from pathlib import Path

TOOLS = Path(__file__).parent
ROOT = TOOLS.parent
PACKS = ROOT / "packs"
sys.path.insert(0, str(TOOLS))
import fda_subjects as F  # noqa: E402
import kries_p1  # noqa: E402
from packlib import build_pack  # noqa: E402

SUBJECT = "FDA Full Mock Papers"
T_REAL1, T_REAL2 = "Paper 1 – Real KEA Papers", "Paper 2 – Real KEA Papers"
T_MOCK1, T_MOCK2 = "Paper 1 – FDA Mock Tests", "Paper 2 – FDA Mock Tests"
T_PRAC2 = "Paper 2 – Practice Papers (new KEA-pattern questions)"
TOPICS = [T_REAL1, T_REAL2, T_MOCK1, T_MOCK2, T_PRAC2]
SETTINGS = {"minPerQ": 1.2, "correct": 1, "wrong": "1/4", "blank": "1/4", "shuffleQ": False, "shuffleO": False}
SETS = 3

# Paper 1: questions per item (≈ share of 10 KEA Group-C GK papers, FDA_PLAN.md §3), in KEA's paper order
P1_PLAN = [("B", 14), ("O", 7), ("H", 5), ("C", 10), ("N", 4), ("F", 16), ("I", 3), ("G", 9), ("L", 5), ("D", 6), ("E", 2), ("J", 2),
           ("K", 2), ("M", 2), ("A", 13)]
# Paper 2: (section, [(topic, n)]) – Kannada counts follow the KEA SDA paper of 27 Oct 2026
P2_PLAN = [
    ("K", [("ಕನ್ನಡ ವರ್ಣಮಾಲೆ", 3), ("ನಾಮಪದ ಮತ್ತು ಸರ್ವನಾಮ", 3), ("ಕ್ರಿಯಾಪದ", 2), ("ಅವ್ಯಯ", 2), ("ಲಿಂಗ, ವಚನ ಮತ್ತು ವಿಭಕ್ತಿ", 3), ("ಸಂಧಿಗಳು", 2),
           ("ಸಮಾಸಗಳು", 1), ("ಕೃದಂತ ಮತ್ತು ತದ್ಧಿತಾಂತ", 1), ("ದ್ವಿರುಕ್ತಿ, ಜೋಡುನುಡಿ, ನುಡಿಗಟ್ಟು, ಗಾದೆ", 4), ("ವಾಕ್ಯ ರಚನೆ", 2), ("ಲೇಖನ ಚಿಹ್ನೆಗಳು", 1),
           ("ಪದಗಳ ಅರ್ಥ ಮತ್ತು ಶುದ್ಧರೂಪ", 2), ("ತತ್ಸಮ-ತದ್ಭವ, ಅನ್ಯದೇಶ್ಯ", 1), ("ಗ್ರಾಮ್ಯ ಮತ್ತು ಗ್ರಾಂಥಿಕ ರೂಪಗಳು", 2), ("ಛಂದಸ್ಸು ಮತ್ತು ಅಲಂಕಾರ", 2),
           ("ಪ್ರಯೋಗ, ಅನುವಾದ, ಕ್ರಮ ಜೋಡಣೆ ಮತ್ತು ಪತ್ರ ಲೇಖನ", 4)]),
    ("E", [("Vocabulary – Synonyms, Antonyms, One-Word Substitution and Spelling", 9), ("Parts of Speech", 4),
           ("Articles, Prepositions and Error Spotting", 5), ("Verbs – Tense, Time and Aspect", 3), ("Auxiliaries and Modals", 1),
           ("Phrasal Verbs / Idioms", 3), ("Transformation – Degrees of Comparison", 1), ("Transformation – Active / Passive Voice", 2),
           ("Transformation – Reported Speech", 1), ("Transformation – Types of Sentences", 2), ("Transformation – Clauses", 1),
           ("Punctuation", 1), ("Sentence Rearrangement, Cloze and Figures of Speech", 2)]),
    ("C", [("Unit 1 – Introduction to Computer", 3), ("Number Systems, Logic Gates and Memory", 4), ("Unit 2 – Operating Systems", 2),
           ("Unit 2 – Window Settings & Advanced Windows", 2), ("Unit 3 – MS Office (Word)", 2), ("Unit 3 – MS Excel", 2),
           ("Unit 3 – MS PowerPoint", 1), ("Unit 3 – Google Platform", 1), ("Shortcut Keys, Function Keys and Abbreviations", 3),
           ("DBMS, Software and Programming Basics", 3), ("Unit 4 – Internet Basics", 2), ("Unit 4 – E-mail", 1),
           ("Unit 5 – Nudi Software & Baraha", 1), ("Unit 6 – Artificial Intelligence", 1), ("Unit 6 – Cyber Security", 1),
           ("Unit 6 – Cyber Law", 1)]),
]
SECTION = {"K": "General Kannada", "E": "General English", "C": "Computer Knowledge"}
BAD = ("passage", "figure", "diagram", "shown below", "given graph", "the image", "ಚಿತ್ರ")  # questions that need what is not shown
MONTH_ORDER = ["December", "November", "October", "September", "August", "July", "June", "May", "April", "March", "February", "January"]


def key(q):
    opts = q["options"].values() if isinstance(q["options"], dict) else q["options"]
    norm = lambda s: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s)).strip().lower()
    return norm(q["question"]) + "|" + "|".join(sorted(norm(o) for o in opts))


def load(f):
    return json.loads((PACKS / f).read_text(encoding="utf-8"))


def practice_papers():
    """Paper 2 practice papers written for ExamSim in KEA's pattern: tools/p2p_k<n>.py (Q1–35), p2p_e<n>.py (Q36–70), p2p_c<n>.py (Q71–100).
    A paper is used only when all three parts are complete."""
    import importlib
    out = []
    for n in range(1, 6):
        qs = []
        for sec, first, last in (("K", 1, 35), ("E", 36, 70), ("C", 71, 100)):
            Q = importlib.import_module(f"p2p_{sec.lower()}{n}").Q
            if sorted(Q) != list(range(first, last + 1)):
                break
            qs += [{"question": Q[i][0], "options": dict(zip("ABCD", Q[i][1])), "answer": "ABCD"[Q[i][2]], "explanation": Q[i][3],
                    "subject": SECTION[sec]} for i in range(first, last + 1)]
        if len(qs) == 100:
            out.append((n, qs))
    return out


def keep(q, subject):
    return {**{k: q[k] for k in ("question", "options", "answer", "explanation", "source") if k in q}, "subject": subject}


def item_name(letter):
    return F.p1_name(letter).split(" · ", 1)[1]


def real_papers():
    """[(paper title, paper no., questions)] from pyq-p1.json, whole papers in printed order."""
    items = iter(kries_p1.PYQ_ITEMS)
    p1, p2 = [], []
    for s in load("pyq-p1.json")["subjects"]:
        for t in s["topics"]:
            kec = "English & Computer" in t["name"]
            qs = [q for st in t["sets"] for q in st["questions"]]
            if kec:
                sec = lambda n: SECTION["K"] if n <= 35 else SECTION["E"] if n <= 70 else SECTION["C"]
                out = [keep(q, sec(int(re.search(r"Q(\d+)$", q["source"]).group(1)))) for q in qs]
                p2.append((t["name"], out))
            else:
                p1.append((t["name"], [keep(q, item_name(next(items))) for q in qs]))
    assert next(items, None) is None, "PYQ_ITEMS does not match pyq-p1.json"
    return p1, p2


def topic_pool(pack_file, topic):
    for s in load(pack_file)["subjects"]:
        for t in s["topics"]:
            if t["name"] == topic:
                return [q for st in t["sets"] for q in st["questions"]]
    raise KeyError(f"{pack_file}: {topic}")


def pick(pool, n, rng, taken, prefer=None):
    """n questions from pool, none taken before, not needing a figure or passage; `prefer` ranks the pool first."""
    seen, cand = set(), []
    for q in pool:
        k = key(q)
        if k in taken or k in seen or any(b in q["question"].lower() for b in BAD):
            continue
        seen.add(k)
        cand.append(q)
    rng.shuffle(cand)
    if prefer:
        cand.sort(key=prefer)
    assert len(cand) >= n, (n, len(cand))
    got = cand[:n]
    taken.update(key(q) for q in got)
    return got


def ca_rank(q):
    """Latest month first: the set tags of item A name the month ('… – October 2026')."""
    m = re.search(r"(" + "|".join(MONTH_ORDER) + r") 2026", q.get("_tag", ""))
    return MONTH_ORDER.index(m.group(1)) if m else len(MONTH_ORDER)


def p1_pools():
    pools = {}
    for letter, *_ in kries_p1.SUBJECTS:
        s = load(f"p1-fda-{letter.lower()}.json")["subjects"][0]
        pools[letter] = [dict(q, _tag=st["name"]) for t in s["topics"] if not t["name"].startswith("KEA Previous-Year")
                         for st in t["sets"] for q in st["questions"] if "Previous-Year" not in st["name"]]
    return pools


def ar_ok(qs):
    """check_packs rule: 3+ assertion–reason questions in a set must not all have the same answer."""
    ans = {q["answer"] for q in qs if "Assertion (A)" in q["question"]}
    return sum("Assertion (A)" in q["question"] for q in qs) < 3 or len(ans) > 1


def mock_sets(taken):
    """Seeded draw; if a paper breaks the assertion–reason rule, draw again with the next seed."""
    for attempt in range(50):
        t = set(taken)
        out = draw(t, f"fda-mock-2027-{attempt}" if attempt else "fda-mock-2027")
        if all(ar_ok(p1) and ar_ok(p2) for _, p1, p2 in out):
            taken |= t
            return out
    raise SystemExit("no seed gave varied assertion–reason answers")


def draw(taken, seed):
    rng = random.Random(seed)
    pools = p1_pools()
    out = []
    for n in range(1, SETS + 1):
        p1 = [keep(q, item_name(L)) for L, k in P1_PLAN for q in pick(pools[L], k, rng, taken, ca_rank if L == "A" else None)]
        p2 = []
        for sec, rows in P2_PLAN:
            for topic, k in rows:
                p2 += [keep(q, SECTION[sec]) for q in pick(topic_pool(f"p2-fda-{sec.lower()}.json", topic), k, rng, taken)]
        assert len(p1) == 100 and len(p2) == 100, (n, len(p1), len(p2))
        out.append((n, p1, p2))
    return out


def balanced(qs):
    """Run new-mock questions through packlib (checks + A–D balance); real papers keep their printed order."""
    tup = lambda q: (q["question"], [q["options"][c] for c in "ABCD"], "ABCD".index(q["answer"]), q["explanation"]) + ((q["source"],) if q.get("source") else ())
    with tempfile.TemporaryDirectory() as d:
        o = Path(d) / "s.json"
        build_pack(o, "tmp", "", [{"name": "S", "topics": [{"name": "T", "sets": [{"name": "1 · x", "questions": [tup(q) for q in qs]}]}]}])
        built = json.loads(o.read_text(encoding="utf-8"))["subjects"][0]["topics"][0]["sets"][0]["questions"]
    return [dict(b, subject=q["subject"]) for b, q in zip(built, qs)]


def main():
    p1_real, p2_real = real_papers()
    taken = {key(q) for _, qs in p1_real + p2_real for q in qs}
    mocks = mock_sets(taken)
    short = lambda name: re.sub(r"\s*\((General Knowledge|English & Computer)\)", "", name)
    topics = [
        {"name": T_REAL1, "sets": [{"name": f"{i} · {short(n)}", "keep_order": True, "questions": qs} for i, (n, qs) in enumerate(p1_real, 1)]},
        {"name": T_REAL2, "sets": [{"name": f"{i} · {short(n)}", "keep_order": True, "questions": qs} for i, (n, qs) in enumerate(p2_real, 1)]},
        {"name": T_MOCK1, "sets": [{"name": f"{n} · FDA Mock Set {n} – Paper 1 (General Knowledge)", "questions": balanced(p1)} for n, p1, _ in mocks]},
        {"name": T_MOCK2, "sets": [{"name": f"{n} · FDA Mock Set {n} – Paper 2 (Kannada, English, Computer)", "questions": balanced(p2)}
                                   for n, _, p2 in mocks]},
        {"name": T_PRAC2, "sets": [{"name": f"{n} · FDA Paper 2 Practice Paper {n} (Kannada, English, Computer)", "questions": balanced(qs)}
                                   for n, qs in practice_papers()]},
    ]
    for t in topics:
        for st in t["sets"]:
            st["tag"] = st["name"].split(" · ", 1)[1]
    n_real = len(p1_real) + len(p2_real)
    desc = (f"Full-length FDA / SDA papers in KEA exam conditions (2 hours per 100 questions, −¼ for a wrong or blank answer; option E skips). "
            f"{n_real} real KEA Group-C style papers kept whole ({len(p1_real)} general-knowledge, {len(p2_real)} Kannada-English-Computer), and "
            f"FDA Mock Sets 1–{SETS}: Paper 1 in the shares KEA used in 10 Group-C GK papers, Paper 2 as 35 Kannada + 35 English + 30 Computer. "
            f"Plus {len(practice_papers())} Paper 2 practice papers of newly written KEA-pattern questions, each answer explained option by option. "
            "The result screen breaks your score down by syllabus item / section.")
    pack = {"examsimPack": 1, "name": SUBJECT, "description": desc,
            "subjects": [{"name": SUBJECT, "icon": "📝", "settings": SETTINGS, "topics": topics}]}
    out = PACKS / "fda-mock-papers.json"
    out.write_text(json.dumps(pack, ensure_ascii=False, indent=1), encoding="utf-8")
    idx_path = PACKS / "index.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8"))
    entry = next((p for p in idx["packs"] if p["file"] == out.name), None)
    if not entry:
        entry = {"file": out.name}
        last = max(i for i, p in enumerate(idx["packs"]) if p["file"].startswith(("p1-fda-", "p2-fda-")))
        idx["packs"].insert(last + 1, entry)
    entry.update({"group": "④ FDA full mock papers", "name": SUBJECT, "description": desc})
    idx_path.write_text(json.dumps(idx, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    smap_path = TOOLS / "syllabus_map.json"
    smap = json.loads(smap_path.read_text(encoding="utf-8"))
    smap[SUBJECT] = {t["name"]: [s["tag"] for s in t["sets"]] for t in topics}
    smap_path.write_text(json.dumps(smap, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for t in topics:
        for st in t["sets"]:
            spread = {L: sum(q["answer"] == L for q in st["questions"]) for L in "ABCD"}
            print(f"{st['name']}: {len(st['questions'])} Q {spread}")


if __name__ == "__main__":
    main()
