"""Deterministic tagger for KEA Kannada-English-Computer (Paper 2) papers.
KEA layout: Q1-35 Kannada, Q36-70 English, Q71-100 Computer (checked on 7 papers). English and computer questions are
sub-tagged by keywords; unmatched ones are counted as 'other'.
Usage: python -I tag_kec.py out.tsv paper.txt [...]"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from extract_q import extract

ENG = [
 ("E_voice_speech", r"passive|activevoice|voice|reportedspeech|indirect|directspeech|narration|speechof|speechform"),
 ("E_arrange_compr", r"passage|rearrange|jumbled|reorder|fragments|figureofspeech|author"),
 ("E_error_punct", r"error|punctuat|correctsentence|incorrectsentence|improve|partofthesentence"),
 ("E_vocab", r"synonym|antonym|opposite|meaning|idiom|phrase|oneword|substitut|spell|prefix|suffix|homonym|diminutive|plural"),
 ("E_grammar", r"article|preposition|conjunction|interjection|tense|verb|adjective|adverb|questiontag|degree|fillin|blank|sentence"),
]
COMP = [
 ("C_msoffice", r"msword|excel|powerpoint|slide|spreadsheet|worksheet|mailmerge|header|footer|font|googlesheet|googledoc|nudi|baraha|ms-|microsoft|wordart|template"),
 ("C_internet_network", r"internet|e-mail|email|gmail|browser|url|http|www|website|web|lan|wan|network|router|modem|protocol|tcp|ipaddress|ipv|wi-fi|wifi|bandwidth|mbps|cloud|googledrive|isdn|transmission"),
 ("C_security_ai_abbr", r"virus|malware|trojan|worm|phishing|hacker|firewall|antivirus|encrypt|decrypt|cyber|itact|captcha|ddos|ransom|chatgpt|gemini|artificialintelligence|standsfor|fullform|expand"),
 ("C_software_os", r"operatingsystem|windows|linux|ms-dos|software|compiler|interpreter|program|language|dbms|database|file|utility|loader|algorithm"),
 ("C_hardware_numbers", r"cpu|processor|ram|rom|cache|memory|harddisk|disk|storage|keyboard|mouse|monitor|printer|scanner|input|output|binary|decimal|hexadecimal|octal|byte|bit|logicgate|gate|truthtable|computer"),
]


def tag(path):
    b = {int(k): re.sub(r"\s+", "", v.lower()) for k, v in extract(path).items()}
    cnt = {"KAN": 35}
    for n in range(36, 101):
        rules, other = (ENG, "E_other") if n <= 70 else (COMP, "C_other")
        t = b.get(n, "")
        lab = next((name for name, rx in rules if re.search(rx, t)), other)
        cnt[lab] = cnt.get(lab, 0) + 1
    return cnt


if __name__ == "__main__":
    cols = ["KAN"] + [n for n, _ in ENG] + ["E_other"] + [n for n, _ in COMP] + ["C_other"]
    rows = [[Path(p).stem] + [tag(p).get(c, 0) for c in cols] for p in sys.argv[2:]]
    with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["paper"] + cols); w.writerows(rows)
    print("\t".join(["paper"] + cols))
    for r in rows:
        print("\t".join(map(str, r)))
