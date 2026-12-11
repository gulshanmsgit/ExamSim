"""FDA / SDA 2027 (KEA Group-C) study plan – a third exam mode next to GPSTR and KRIES (owner's request, 10 Dec 2026).

Exams: Kannada language test 8 Jan 2027 (only for candidates without Kannada as a 1st/2nd language in SSLC), FDA Paper 1 and
Paper 2 on 10 Jan 2027, SDA on 17 Jan 2027. Each paper 100 questions, 2 hours, −0.25 for a wrong or unshaded answer, 35 % to qualify.
Subjects come from tools/fda_subjects.py (Paper 1 = KRIES items A–O, Paper 2 = Kannada 35 + English 35 + Computer 30).
Hours follow the previous-year analysis in FDA_PLAN.md: Paper 1 time is split by each item's share of the paper, Paper 2 by its
marks; heavy items are studied first. 11 Dec – 2 Jan learning, 3 – 9 Jan revision with full mocks on 3, 6 and 8 Jan.
The learner can recalculate the calendar from their own hours in the app (Study plan → plan settings).

Writes packs/fda-2027-plan.json and adds it to packs/index.json (group '① Start here').
Usage: python tools/make_fda_plan.py"""
import datetime as dt
import json
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import fda_subjects as F  # noqa: E402
import kries_p1  # noqa: E402

OUT = ROOT / "packs" / "fda-2027-plan.json"
TALLY = TOOLS / "fda_analysis" / "gk_tally.tsv"
# gk_tally.tsv column → (area shown on the Study plan banner, FDA Paper 1 items)
AREAS = [("SCI", "General science", "B"), ("CA", "Current affairs", "A"), ("HIS", "History of India", "F"),
         ("MA", "Mental ability + SSLC arithmetic", "O, H"), ("GEO", "Geography (India + Karnataka)", "C"),
         ("POL", "Constitution & public administration", "G"), ("RD", "Rural development, Panchayat Raj, co-ops", "L"),
         ("KHIS", "Karnataka social & cultural history", "I"), ("ECO", "Indian economy", "K"), ("ENV", "Environment", "N"),
         ("KECO", "Karnataka economy", "K"), ("SOC", "Social science / Indian society", "D, E"),
         ("ST", "Science & technology in administration", "M"), ("LR", "Land reforms & social change", "J")]
# tally rows in exam order (oldest first) and their labels
PAPERS = [("klc_asst_p1_2024", "Legislative Council Asst 2024"), ("vao_p1_2024", "VAO 2024"),
          ("hk_gk_21dec25", "HK 21 Dec 2025"), ("nhk_gk_11jan26", "NHK 11 Jan 2026"), ("nhk_gk_25jan26", "NHK 25 Jan 2026"),
          ("hk_gk_22feb26", "HK 22 Feb 2026"), ("hk_gk_09may26", "HK 9 May 2026"), ("nhk_gk_10may26", "NHK 10 May 2026"),
          ("hk_gk_04jul26", "HK 4 Jul 2026"), ("sda_gk_26oct26_blocks", "SDA 26 Oct 2026")]
RECENT = 4  # the last 4 papers (May – Oct 2026) show the direction of the trend


def level(avg, high, medium):
    return "High" if avg >= high else "Medium" if avg >= medium else "Low"


KEC_TALLY = TOOLS / "fda_analysis" / "kec_tally.tsv"
# kec_tally.tsv rows in exam order (oldest first)
KEC_PAPERS = [("klc_asst_kec_2024", "Legislative Council Asst 2024"), ("hk_kec_21dec25", "HK 21 Dec 2025"),
              ("nhk_kec_11jan26", "NHK 11 Jan 2026"), ("nhk_kec_25jan26", "NHK 25 Jan 2026"), ("hk_kec_22feb26", "HK 22 Feb 2026"),
              ("hk_kec_27apr26", "HK 27 Apr 2026")]
KEC_AREAS = [("General English (Q36–70)", [("E_grammar", "Grammar – tenses, articles, prepositions, parts of speech"),
                                           ("E_vocab", "Vocabulary – synonyms, antonyms, one-word, idioms, spelling"),
                                           ("E_arrange_compr", "Sentence arrangement, cloze, comprehension"),
                                           ("E_error_punct", "Error spotting and punctuation"),
                                           ("E_voice_speech", "Active/passive voice, reported speech")]),
             ("Computer Knowledge (Q71–100)", [("C_hardware_numbers", "Hardware, memory, number systems"),
                                               ("C_msoffice", "MS Office – Word, Excel, PowerPoint"),
                                               ("C_internet_network", "Internet, e-mail, networks"),
                                               ("C_software_os", "Software, operating systems, DBMS"),
                                               ("C_security_ai_abbr", "Cyber security, AI, abbreviations")])]
# General Kannada sub-areas of the KEA SDA paper of 27 Oct 2026 (fda_analysis/kan_sda.txt; the only Kannada section read item by item)
KAN_SDA = [("Parts of speech – nama, sarvanama, avyaya, dhatu, kriyapada", 8), ("Sentence and poem-line rearrangement", 4),
           ("Letters, punctuation, Kannada numerals, spelling", 4), ("Chandassu, alankara, prayoga, artha vyatyasa", 4),
           ("Varnamale – gunitakshara, uchcharana sthana", 3), ("Linga, vachana, vibhakti", 3), ("Proverbs and English→Kannada words", 3),
           ("Sandhi", 2), ("Jodunudi", 2), ("Gramya – granthika", 2)]
KEC_RECENT = 3


def p2_trend():
    """Paper 2 weightage: Kannada sub-areas from the SDA 2026 paper, English and Computer from the hand tally of 6 KEC papers."""
    lines = KEC_TALLY.read_text(encoding="utf-8").split(chr(10))
    head = lines[0].split(chr(9))
    rows = {r[0]: dict(zip(head[1:], map(int, r[1:]))) for r in (ln.split(chr(9)) for ln in lines[1:] if ln.strip())}
    assert set(rows) == {k for k, _ in KEC_PAPERS}, set(rows) ^ {k for k, _ in KEC_PAPERS}
    areas = [{"group": "General Kannada (Q1–35) · SDA 27 Oct 2026", "label": lbl, "items": "", "values": [n], "avg": n, "min": n, "max": n,
              "recent": n, "level": level(n, 4, 2)} for lbl, n in KAN_SDA]
    for group, cols in KEC_AREAS:
        part = []
        for col, lbl in cols:
            v = [rows[k][col] for k, _ in KEC_PAPERS]
            avg = round(sum(v) / len(v), 1)
            part.append({"group": group, "label": lbl, "items": "", "values": v, "avg": avg, "min": min(v), "max": max(v),
                         "recent": round(sum(v[-KEC_RECENT:]) / KEC_RECENT, 1), "level": level(avg, 7, 4)})
        areas += sorted(part, key=lambda a: -a["avg"])
    return {"paper": "p2", "title": "Paper 2 weightage · what KEA asks in Kannada, English and Computer",
            "papers": [lbl for _, lbl in KEC_PAPERS], "recentN": KEC_RECENT, "areas": areas,
            "note": "Always 35 Kannada + 35 English + 30 Computer. Kannada rows: the SDA paper of 27 Oct 2026. English and Computer: "
                    f"average of 6 KEA KEC papers (2024 – Apr 2026); ↑/↓ = the last {KEC_RECENT} papers asked noticeably more/less. "
                    "Some computer questions per paper were unreadable, so Computer rows add up to ~24."}


def p1_trend():
    """Paper 1 weightage per area from the hand tally of 10 KEA Group-C GK papers (FDA_PLAN.md §3), for the plan banner."""
    lines = TALLY.read_text(encoding="utf-8").split(chr(10))
    head = lines[0].split(chr(9))
    rows = {r[0]: dict(zip(head[1:], map(int, r[1:]))) for r in (ln.split(chr(9)) for ln in lines[1:] if ln.strip())}
    assert set(rows) == {k for k, _ in PAPERS}, set(rows) ^ {k for k, _ in PAPERS}
    areas = []
    for col, label, items in AREAS:
        v = [rows[k][col] for k, _ in PAPERS]
        avg = round(sum(v) / len(v), 1)
        areas.append({"label": label, "items": items, "values": v, "avg": avg, "min": min(v), "max": max(v),
                      "recent": round(sum(v[-RECENT:]) / RECENT, 1), "level": level(avg, 8, 3)})
    areas.sort(key=lambda a: -a["avg"])
    return {"paper": "p1", "title": "Paper 1 weightage · trend of 10 KEA Group-C GK papers",
            "papers": [lbl for _, lbl in PAPERS], "recentN": RECENT, "areas": areas,
            "note": "Questions per 100, counted by hand from each paper (2024 – Oct 2026). Bar = average; ↑/↓ = the last "
                    f"{RECENT} papers asked noticeably more/less. A few questions per paper were unreadable, so rows add up to ~96."}
START, LEARN_END, EXAM = dt.date(2026, 12, 11), dt.date(2027, 1, 2), dt.date(2027, 1, 10)
WEEKDAY_H, WEEKEND_H = 4.0, 7.0
P1_SHARE_OF_DAY = 0.62
REV = {  # revision days: (date, phase, p1 rows, p2 rows)
    dt.date(2027, 1, 3): ("MOCK TEST", ["P1-FX-01"], ["P2-FX-01"]),
    dt.date(2027, 1, 4): ("Revision", ["P1-FX-04"], ["P2-FX-04"]),
    dt.date(2027, 1, 5): ("Revision", ["P1-FX-05"], ["P2-FX-05"]),
    dt.date(2027, 1, 6): ("MOCK TEST", ["P1-FX-02"], ["P2-FX-02"]),
    dt.date(2027, 1, 7): ("Revision", ["P1-FX-06"], ["P2-FX-06"]),
    dt.date(2027, 1, 8): ("MOCK TEST", ["P1-FX-03"], ["P2-FX-03"]),
    dt.date(2027, 1, 9): ("Revision", ["P1-FX-07"], ["P2-FX-07"]),
}
P1_REV = [("P1-FX-01", "Full mock 1 – Paper 1 (100 Q, 2 h, −0.25) + analysis", 3.0),
          ("P1-FX-02", "Full mock 2 – Paper 1 (100 Q, 2 h, −0.25) + analysis", 3.0),
          ("P1-FX-03", "Full mock 3 – Paper 1 (100 Q, 2 h, −0.25) + analysis", 3.0),
          ("P1-FX-04", "Revise science, history and geography notes; mistakes from mock 1", 2.5),
          ("P1-FX-05", "Current affairs Nov–Dec 2026; Karnataka schemes and budget", 2.5),
          ("P1-FX-06", "Mental ability speed practice; Constitution and Panchayat Raj", 2.5),
          ("P1-FX-07", "Light revision: weak topics, KEA previous-year questions", 2.0)]
P2_REV = [("P2-FX-01", "Full mock 1 – Paper 2 (35 Kannada + 35 English + 30 Computer, 2 h) + analysis", 3.0),
          ("P2-FX-02", "Full mock 2 – Paper 2 + analysis", 3.0),
          ("P2-FX-03", "Full mock 3 – Paper 2 + analysis", 3.0),
          ("P2-FX-04", "Kannada grammar quick revision: sandhi, samasa, vibhakti, prayoga", 1.5),
          ("P2-FX-05", "English vocabulary and error spotting – mistakes notebook", 1.5),
          ("P2-FX-06", "Computer shortcuts, number systems, Nudi – one-page notes", 1.5),
          ("P2-FX-07", "Light revision: KEA previous-year Kannada-English-Computer questions", 1.5)]


def hours_of(d):
    return WEEKEND_H if d.weekday() >= 5 else WEEKDAY_H


def p1_rows(budget):
    """(letter, group name, rows[(id, topic, coverage, priority, hours)]) – each item gets its share of the Paper 1 hours."""
    out = []
    for letter, _name, _icon, topics in kries_p1.SUBJECTS:
        ids = F.p1_plan_ids(letter)
        items = [(t, cov, pri, hrs) for t, cov, pri, hrs, _ in topics] + [
            (kries_p1.pyq_topic(letter), f"({letter}) Real KEA general-paper questions of this item", "High", 0.5)]
        total, sub_h = sum(h for *_, h in items), budget * F.P1_SHARE[letter]
        rows = [(ids[t], t, cov, pri if F.p1_priority(letter) != "Low" else "Low", max(0.25, round(sub_h * h / total * 4) / 4)) for t, cov, pri, h in items]
        out.append((letter, F.p1_name(letter).split(" · ", 1)[1], rows))
    return out


def p2_rows(budget):
    out = []
    for k, name, _icon, marks, topics in F.P2_SUBJECTS:
        ids = F.p2_plan_ids(k)
        items = [(t, cov, pri, hrs) for t, cov, pri, hrs, _ in topics] + [(F.P2_PYQ[k][0], "Real KEA Kannada-English-Computer questions", "High", 0.75)]
        total, sub_h = sum(h for *_, h in items), budget * marks / 100
        out.append((k, name.split(" · ", 1)[1], [(ids[t], t, cov, pri, max(0.25, round(sub_h * h / total * 4) / 4)) for t, cov, pri, h in items]))
    return out


def lay(rows, days, share):
    """Put rows on the days in order; each day offers hours × share. Returns {id: [dates]} and {date: [ids]}."""
    when, on = {}, {d: [] for d in days}
    i, left = 0, hours_of(days[0]) * share
    for pid, _t, _c, _p, h in rows:
        need, dates = h, when.setdefault(pid, [])
        while need > 1e-6:
            if left <= 1e-6:  # this day is full: next day (the last day takes whatever is left)
                if i < len(days) - 1:
                    i += 1
                    left = hours_of(days[i]) * share
                else:
                    left = need
            if days[i].isoformat() not in dates:
                dates.append(days[i].isoformat())
                on[days[i]].append(pid)
            take = min(need, left)
            need -= take
            left -= take
    return when, on


def sheet_groups(groups, when, meta):
    out = []
    for _k, g, rs in groups:
        rows = [{"id": pid, "subject": g, "topic": topic, "coverage": cov, "priority": pri, "hours": hrs, "start": when[pid][0], "target": when[pid][-1],
                 "day": dt.date.fromisoformat(when[pid][0]).strftime("%a"), "status": "Not Started", "rev1": "No", "rev2": "No",
                 "confidence": None, "tip": "", "notes": ""} for pid, topic, cov, pri, hrs in rs]
        out.append({"name": g, "meta": [meta(_k), f"{len(rows)} topics"], "rows": rows})
    return out


def main():
    learn = [START + dt.timedelta(days=i) for i in range((LEARN_END - START).days + 1)]
    have = sum(hours_of(d) for d in learn)
    g1, g2 = p1_rows(have * P1_SHARE_OF_DAY), p2_rows(have * (1 - P1_SHARE_OF_DAY))
    # heavy Paper 1 items first (share of the paper), Paper 2 subjects side by side in the order Kannada, English, Computer
    order1 = sorted(g1, key=lambda g: -F.P1_SHARE[g[0]])
    r1 = [r for _, _, rs in order1 for r in rs]
    r2 = [r for i in range(max(len(rs) for _, _, rs in g2)) for _, _, rs in g2 if i < len(rs) for r in [rs[i]]]
    w1, on1 = lay(r1, learn, P1_SHARE_OF_DAY)
    w2, on2 = lay(r2, learn, 1 - P1_SHARE_OF_DAY)
    when = {**w1, **w2}
    rev1 = ("Revision & Mocks", "Revision & Mocks", P1_REV)
    rev2 = ("Revision & Mocks", "Revision & Mocks", P2_REV)
    for d, (_ph, ids1, ids2) in REV.items():
        for pid in ids1 + ids2:
            when.setdefault(pid, []).append(d.isoformat())
    names = {pid: t for _, _, rs in g1 + g2 for pid, t, *_ in rs}
    names.update({pid: t for pid, t, _h in P1_REV + P2_REV})
    cal = []
    for d in learn:
        cal.append({"date": d.isoformat(), "day": d.strftime("%a"), "phase": "Learning", "hours": hours_of(d),
                    "p1": [f"{p} {names[p]}" for p in on1[d]], "p2": [f"{p} {names[p]}" for p in on2[d]],
                    "habit": "15 min current affairs (Karnataka + national) · 10 English words", "done": False})
    for d, (ph, ids1, ids2) in REV.items():
        cal.append({"date": d.isoformat(), "day": d.strftime("%a"), "phase": ph, "hours": hours_of(d),
                    "p1": [f"{p} {names[p]}" for p in ids1], "p2": [f"{p} {names[p]}" for p in ids2],
                    "habit": "Sleep on time; revise the mistakes notebook" + (" · Kannada language test today, if you need it" if d == dt.date(2027, 1, 8) else ""),
                    "done": False})
    rev_rows = lambda rows: [(pid, t, "Full mocks in the KEA pattern and revision", "High", h) for pid, t, h in rows]
    groups1 = sheet_groups(g1 + [("X", "Revision & Mocks", rev_rows(P1_REV))], when,
                           lambda k: "Revision" if k == "X" else f"FDA Paper 1 item ({k}) · ~{round(F.P1_SHARE[k] * 100)} of 100 Q")
    groups2 = sheet_groups(g2 + [("X", "Revision & Mocks", rev_rows(P2_REV))], when,
                           lambda k: "Revision" if k == "X" else f"FDA Paper 2 · {F.P2_BY_KEY[k][2]} of 100 marks")
    topics_of = lambda rs, name: [{"name": t, "plan": {"id": pid, "start": when[pid][0], "end": when[pid][-1], "priority": pri, "tip": "", "coverage": cov}}
                                  for pid, t, cov, pri, _h in rs]
    subjects = [{"name": F.p1_name(k), "icon": kries_p1.LETTERS[k][1], "topics": topics_of(rs, g)} for k, g, rs in g1]
    subjects += [{"name": F.P2_BY_KEY[k][0], "icon": F.P2_BY_KEY[k][1], "topics": topics_of(rs, g)} for k, g, rs in g2]
    marks = {F.p1_name(k): F.P1_SHARE[k] for k, _, _ in g1}
    marks.update({F.P2_BY_KEY[k][0]: F.P2_BY_KEY[k][2] for k, _, _ in g2})
    pack = {
        "examsimPack": 1,
        "name": "Study plan · FDA / SDA 2027 (KEA Group-C)",
        "description": "Exam mode for KEA's First and Second Division Assistant exam: Paper 1 (General Knowledge) and Paper 2 (Kannada, English, "
                       "Computer) on 10 Jan 2027 for FDA, 17 Jan for SDA. A plan from 11 Dec weighted by what 10 KEA Group-C papers actually asked "
                       "(science, current affairs, history, mental ability and geography first), with three full mocks on 3, 6 and 8 Jan. "
                       "Importing it switches the app to FDA mode; switch back any time in Profile → Exam mode.",
        "subjects": subjects,
        "studyPlan": {
            "key": "fda", "title": "FDA / SDA 2027 study plan", "examDate": EXAM.isoformat(),
            "exams": [{"paper": "Kannada test (if needed)", "date": "2027-01-08"}, {"paper": "FDA Paper 1 & 2", "date": "2027-01-10"},
                      {"paper": "SDA", "date": "2027-01-17"}],
            "papers": ["p1", "p2"], "marks": marks, "trend": p1_trend(), "trends": {"p1": p1_trend(), "p2": p2_trend()},
            "notes": ["Each paper: 100 questions, 100 marks, 2 hours, OMR. −0.25 for a wrong answer and −0.25 for a question left unshaded "
                      "(shade the 5th circle to skip without penalty). 35 % in each paper to qualify; rank = Paper 1 + Paper 2.",
                      "Paper 1 weights are the average of 10 KEA Group-C GK papers (2024 – Oct 2026); Paper 2 is always 35 Kannada + 35 English + 30 Computer.",
                      "FDA mode shows only the subjects and topics in this plan."],
            "statuses": ["Not Started", "In Progress", "Completed", "Review Required"],
            "sheets": {"p1": {"title": "PAPER 1 (GENERAL KNOWLEDGE) — FDA / SDA 2027", "source": "KEA notification, Paper 1 items 1–15 (= KRIES items A–O)",
                              "howTo": "Heavy items first: science, current affairs, history, mental ability and geography are ~60 of the 100 questions.",
                              "groups": groups1},
                       "p2": {"title": "PAPER 2 (KANNADA, ENGLISH, COMPUTER) — FDA / SDA 2027", "source": "KEA notification, Paper 2",
                              "howTo": "Questions 1–35 Kannada grammar, 36–70 English, 71–100 Computer.", "groups": groups2}},
            "calendar": cal},
    }
    OUT.write_text(json.dumps(pack, ensure_ascii=False, indent=1), encoding="utf-8")
    idx_path = ROOT / "packs" / "index.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8"))
    entry = next((p for p in idx["packs"] if p["file"] == OUT.name), None)
    if not entry:
        at = max(i for i, p in enumerate(idx["packs"]) if "①" in p.get("group", "")) + 1
        entry = {"group": "① Start here", "file": OUT.name}
        idx["packs"].insert(at, entry)
    entry.update({"name": pack["name"], "description": pack["description"]})
    idx_path.write_text(json.dumps(idx, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n1, n2 = (sum(len(g["rows"]) for g in gs) for gs in (groups1, groups2))
    print(f"FDA plan: {len(cal)} days {cal[0]['date']} – {cal[-1]['date']}, {n1} Paper 1 rows, {n2} Paper 2 rows, "
          f"{have:.0f} learning hours; last learning topic on {max(max(v) for k, v in when.items() if 'FX' not in k)}")


if __name__ == "__main__":
    main()
