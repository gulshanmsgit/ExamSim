"""Build the FDA / SDA 2027 subject packs (tools/fda_subjects.py): p1-fda-a … p1-fda-o and p2-fda-k, p2-fda-e, p2-fda-c.

Paper 1 packs copy every set of the KRIES Paper 1 packs (build those first: python tools/build_subject.py p1-kries-a …).
Paper 2 packs copy the GPSTR General Kannada / English / Computer Literacy sets, add the new FDA modules and the real KEA
Kannada-English-Computer questions. Writes packs/<key>.json, the packs/index.json entries and the sets of each topic in
tools/syllabus_map.json. Run tools/check_packs.py afterwards.
Usage: python tools/build_fda.py            (all)
       python tools/build_fda.py p2-fda-e   (some)"""
import importlib
import json
import re
import sys
import unicodedata
from pathlib import Path

TOOLS = Path(__file__).parent
ROOT = TOOLS.parent
PACKS = ROOT / "packs"
sys.path.insert(0, str(TOOLS))
import fda_subjects as F  # noqa: E402
import kries_p1  # noqa: E402
from packlib import build_pack  # noqa: E402

_cache = {}


def pack(f):
    if f not in _cache:
        _cache[f] = json.loads((PACKS / f).read_text(encoding="utf-8"))
    return _cache[f]


def qkey(q, opts):
    norm = lambda s: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s)).strip().lower()
    return norm(q) + "|" + "|".join(sorted(norm(o) for o in opts))


def as_tuple(q):
    t = (q["question"], [q["options"][k] for k in "ABCD"], "ABCD".index(q["answer"]), q.get("explanation", ""))
    return t + ((q["source"],) if q.get("source") else ())


class Subject:
    """Collects the sets of one subject, topic by topic, dropping questions already in the subject."""

    def __init__(self):
        self.seen, self.sets, self.notes = set(), {}, {}

    def add(self, topic, tag, questions, keep_order):
        qs = []
        for q in questions:
            k = qkey(q[0], q[1])
            if k not in self.seen:
                self.seen.add(k)
                qs.append(q)
        if len(qs) >= 4:
            self.sets.setdefault(topic, []).append({"tag": tag, "questions": qs, **({"keep_order": True} if keep_order else {})})
        elif qs and self.sets.get(topic):  # a short tail joins the topic's last set
            self.sets[topic][-1]["questions"].extend(qs)

    def pull(self, topic, f, src):
        t = next((t for s in pack(f)["subjects"] for t in s["topics"] if t["name"] == src), None)
        assert t, f"{f}: no topic {src!r}"
        for st in t["sets"]:
            self.add(topic, st["name"].split(" · ", 1)[-1], [as_tuple(q) for q in st["questions"]], True)
        for n in t.get("notes", []):
            have = self.notes.setdefault(topic, [])
            if n["title"] not in {x["title"] for x in have}:
                have.append({"title": n["title"], "md": n["md"]})

    def topics(self, names, plan):
        out = []
        for name in names:
            sets = self.sets.get(name)
            if not sets:
                continue
            out.append({"name": name, "plan": {"id": plan[name]},
                        "sets": [{"name": f"{i} · {s['tag']}", **s} for i, s in enumerate(sets, 1)],
                        **({"notes": self.notes[name]} if name in self.notes else {})})
        return out


def p1(letter):
    name, icon, _ = kries_p1.LETTERS[letter]
    sub = Subject()
    src = pack(f"p1-kries-{letter.lower()}.json")["subjects"][0]
    assert src["name"] == name, src["name"]
    for t in src["topics"]:
        for st in t["sets"]:
            sub.add(t["name"], st["name"].split(" · ", 1)[-1], [as_tuple(q) for q in st["questions"]], True)
        if t.get("notes"):
            sub.notes[t["name"]] = [{"title": n["title"], "md": n["md"]} for n in t["notes"]]
    return F.p1_name(letter), icon, sub.topics(kries_p1.topic_names(letter), F.p1_plan_ids(letter))


def kec_pyq(k):
    """Real KEA Kannada-English-Computer questions of the section that belongs to subject k (by question number)."""
    _name, lo, hi = F.P2_PYQ[k]
    out = []
    for s in pack("pyq-p1.json")["subjects"]:
        for t in s["topics"]:
            if "English & Computer" not in t["name"]:
                continue
            for st in t["sets"]:
                for q in st["questions"]:
                    n = int(re.search(r"Q(\d+)$", q["source"]).group(1))
                    if lo <= n <= hi:
                        out.append(as_tuple(q))
    return out


def p2(k):
    name, icon, _marks, topics = F.P2_BY_KEY[k]
    sub = Subject()
    mod = importlib.import_module(F.P2_MODULES[k])
    new = mod.TOPICS
    unknown = set(new) - {t[0] for t in topics}
    assert not unknown, f"{F.P2_MODULES[k]}: topics not in fda_subjects: {unknown}"
    for tname, _cov, _pri, _hrs, pulls in topics:
        for f, src in pulls:
            sub.pull(tname, f, src)
        for tag, qs in new.get(tname, []):
            sub.add(tname, tag.split(" · ", 1)[-1], qs, False)
        for n in getattr(mod, "NOTES", {}).get(tname, []):
            sub.notes.setdefault(tname, []).append(n)
    pyq_name = F.P2_PYQ[k][0]
    real = kec_pyq(k)
    for i in range(0, len(real), 25):
        sub.add(pyq_name, f"Previous-Year Questions – KEA papers {i // 25 + 1}", real[i:i + 25], True)
    return name, icon, sub.topics(F.p2_topic_names(k), F.p2_plan_ids(k))


def build(key):
    paper, _, letter = key.split("-")
    name, icon, topics = p1(letter.upper()) if paper == "p1" else p2(letter.upper())
    n_sets, n_q = sum(len(t["sets"]) for t in topics), sum(len(s["questions"]) for t in topics for s in t["sets"])
    title = name.replace(" – ", " — ", 1)
    if paper == "p1":
        desc = (f"FDA / SDA 2027 Paper 1 item ({letter.upper()}): {len(topics)} topics, {n_sets} sets, {n_q} questions – the KRIES Paper 1 sets of the same "
                "syllabus item (same KEA general paper) plus real KEA questions. Shown in FDA mode.")
    else:
        desc = (f"FDA / SDA 2027 Paper 2: {len(topics)} topics, {n_sets} sets, {n_q} questions – the GPSTR sets, new topics for what KEA asks "
                "in its Kannada-English-Computer paper, and real KEA questions. Shown in FDA mode.")
    out = PACKS / f"{key}.json"
    build_pack(out, title, desc, [{"name": name, "icon": icon, "topics": topics}])
    idx_path = PACKS / "index.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8"))
    entry = next((p for p in idx["packs"] if p["file"] == out.name), None)
    if not entry:
        entry = {"file": out.name}
        last = max((i for i, p in enumerate(idx["packs"]) if p["file"].startswith(("p1-fda-", "p2-fda-"))), default=None)
        if last is None:
            last = max(i for i, p in enumerate(idx["packs"]) if p["file"].startswith("p1-kries-"))
        idx["packs"].insert(last + 1, entry)
    entry.update({"group": F.P1_GROUP if paper == "p1" else F.P2_GROUP, "name": title, "description": desc})
    idx_path.write_text(json.dumps(idx, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    smap_path = TOOLS / "syllabus_map.json"
    smap = json.loads(smap_path.read_text(encoding="utf-8"))
    smap[name] = {t["name"]: [s["tag"] for s in t["sets"]] for t in topics}
    smap_path.write_text(json.dumps(smap, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{key}: {len(topics)} topics, {n_sets} sets, {n_q} questions")


if __name__ == "__main__":
    keys = sys.argv[1:] or F.pack_keys()
    bad = [k for k in keys if k not in F.pack_keys()]
    if bad:
        sys.exit(f"unknown keys {bad}; keys: {', '.join(F.pack_keys())}")
    for k in keys:
        build(k)
