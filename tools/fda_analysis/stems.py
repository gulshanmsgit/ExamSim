"""Print question number + first W chars of the English text, compact. Usage: python -I stems.py <ocr.txt> [W]"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from classify import clean_blocks

b = clean_blocks(sys.argv[1])
w = int(sys.argv[2]) if len(sys.argv) > 2 else 60
out = []
for n in range(1, 101):
    t = re.sub(r"\s+", " ", b.get(n, "~")).strip()
    t = re.sub(r"^(Consider|Read|Match|Identify|Which|Choose|Select|Find)( the| of the)?( following)?( statements?)?( regarding| about| with| related to)?", "", t, flags=re.I).strip()
    out.append(f"{n}:{t[:w]}")
print(" | ".join(out).encode("ascii", "replace").decode())
