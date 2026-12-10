"""Extract English question blocks (number -> text) from a KEA bilingual OCR draft.
Usage: python -I extract_q.py <ocr.txt> -> prints JSON {n: text}"""
import json, re, sys
from pathlib import Path


def ascii_ratio(s):
    s = s.replace(" ", "")
    return sum(c.isascii() for c in s) / max(1, len(s))


def extract(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    blocks, cur_n, cur = {}, None, []
    qre = re.compile(r"^\s*(\d{1,3})\s*[.,]\s*(.*)")

    def flush():
        if cur_n is not None:
            txt = " ".join(cur)
            if ascii_ratio(txt) > 0.85 and len(txt) > 15:
                old = blocks.get(cur_n)
                if old is None or len(txt) > len(old):
                    blocks[cur_n] = txt

    for ln in lines:
        if ln.startswith("=== page"):
            flush(); cur_n, cur = None, []
            continue
        m = qre.match(ln)
        if m and 1 <= int(m.group(1)) <= 100 and not re.match(r"^\s*\(\d\)", ln):
            n = int(m.group(1))
            # accept only a plausible next question number (avoid option lines like '1.')
            if cur_n is None or n == cur_n + 1 or n not in blocks:
                flush(); cur_n, cur = n, [m.group(2)]
                continue
        if cur_n is not None and not re.search(r"SPACEFORROUGH|ROUGH WORK", ln, re.I):
            cur.append(ln)
    flush()
    return blocks


if __name__ == "__main__":
    print(json.dumps(extract(sys.argv[1]), ensure_ascii=True, indent=0))
