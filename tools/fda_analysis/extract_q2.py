"""Robust English-question extractor for KEA OCR drafts whose question numbers are partly lost (watermarked 2026 papers).
A question = the lines up to and including its option-(4) line. English units are kept (ASCII ratio), then numbered:
an explicit leading 'N.' wins; otherwise previous number + 1.
Usage (module): extract(path) -> {n: text}"""
import re
from pathlib import Path

SKIP = re.compile(r"SPACE ?FOR ?ROUGH|ROUGH ?WORK|invigilator|OMR|candidate|NHKEC|NHKGS|KSKA|GSKM|^A1$|^AI$", re.I)
OPT4 = re.compile(r"\(\s*4\s*[)?]|^\s*4\)|\b4\)\s")
NUM = re.compile(r"^\s*(\d{1,3})\s*[.,:]\s*(.*)")


def ascii_ratio(s):
    s = s.replace(" ", "")
    return sum(c.isascii() for c in s) / max(1, len(s))


def units(path):
    cur, out = [], []
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        if ln.startswith("=== page") or SKIP.search(ln.strip()) or not ln.strip():
            continue
        cur.append(ln.strip())
        joined = " ".join(cur)
        # a question ends at its option (4), but only once options (1)-(3) have been seen in it
        if OPT4.search(ln) and all(re.search(r"\(\s*%d\s*[)?]|%d\)" % (k, k), joined) for k in (1, 2, 3)):
            out.append(cur); cur = []
    return out


def extract(path):
    res, last = {}, 0
    for u in units(path):
        txt = " ".join(u)
        if ascii_ratio(txt) < 0.85 or len(txt) < 20:
            continue
        m = NUM.match(u[0])
        n = int(m.group(1)) if m and 1 <= int(m.group(1)) <= 100 and abs(int(m.group(1)) - last) <= 5 else last + 1
        if m and n == int(m.group(1)):
            txt = " ".join([m.group(2)] + u[1:])
        if n > 100:
            continue
        if n not in res or len(txt) > len(res[n]):
            res[n] = txt
        last = n
    return res
