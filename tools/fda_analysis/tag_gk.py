"""Deterministic topic tagger for KEA GK (Paper 1) papers.
1. Pull English question text from the OCR draft (extract_q.clean_blocks).
2. Score each question against keyword lists for the FDA syllabus areas (count of hits, weighted).
3. KEA writes GK papers in syllabus blocks, so smooth: a question whose label differs from both neighbours, while the
   neighbours agree, takes the neighbours' label (unless its own score is strong). Untagged questions take the block label.
Usage: python -I tag_gk.py out.tsv paper1.txt [paper2.txt ...]   -> per-paper counts (TSV) + per-question CSV next to it"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from extract_q import extract

CATS = ["SCI", "CA", "MA", "GEO", "ENV", "HIS", "KHIS", "POL", "ECO", "KECO", "RD", "LR", "ST", "SOC"]
KW = {
 "SCI": "vitamin protein disease virus bacteria vaccine blood heart kidney liver gene dna chromosome hormone enzyme photosynth organelle"
        " nutrition deficiency acid base salt metal element compound chemical reaction oxygen hydrogen nitrogen gas atom molecule electron"
        " force velocity acceleration mass gravity newton light lens mirror refraction reflection sound wave frequency electric current"
        " voltage resistance magnet heat temperature pressure density physics chemistry biology satellite rocket nuclear laser siunit"
        " solution boil freez corrosion fuel combustion digestion respiration insulin anemia blood pollen seed species fungi algae",
 "CA": "2024 2025 2026 recently recent award prize winner won olympic worldcup championship tournament trophy cricket summit chiefguest"
       " launched appointed ranking theme observed celebrat bharatratna padma nobel booker mascot mission operation 'project"
       " headquarters agreement fide grandmaster medal sahityaakademi filmaward",
 "MA": "seriesof missingnumber nextnumber codedas codedin oddoneout simpleinterest compoundinterest profit loss% clock venndiagram"
       " probability perimeter divisible simplify h.c.f l.c.m facingnorth facingsouth turnsright turnsleft turnright yearsago"
       " averageage averageweight pipes triangles diagram dice valueof thesumof partnership fill.atank trainrunning crossesapole"
       " km/h metres percentage ratiobetween intheratio letterseries arrangedin rankedas isrelatedto pointingto",
 "GEO": "river mountain plateau peak lake dam reservoir soil monsoon rainfall latitude longitude tropic equator ocean island strait"
        " gulf desert continent statecapital border census irrigation mineral coal ironore harbour"
        " waterfall falls cauvery kaveri tungabhadra godavari himalaya deccan coast atmosphere troposphere volcano rock cyclone"
        " wind tide estuar cloud humidity elnino lanina kharif rabi",
 "ENV": "environment pollution climate globalwarming greenhouse ozone biodiversity wildlife sanctuary nationalpark tigerreserve"
        " forest ecolog ramsar wetland carbon emission renewable chipko appiko gadgil kasturirangan waste plastic endangered iucn"
        " cop2 cop3 unfccc smog disaster sustainable sdg bod biochemicaloxygen",
 "HIS": "harappa indus vedic rigveda maurya ashoka gupta kushana buddha buddhis jain tirthankar mahavira sangam chola pallava pandya"
        " sultanate khalji tughlaq lodi mughal akbar babur aurangzeb shivaji maratha peshwa british eastindia governor-general viceroy"
        " cornwallis dalhousie 1857 revolt congress session gandhi nehru tilak gokhale bose bhagatsingh jallianwala swadeshi"
        " noncooperation civildisobedience quitindia dandi khilafat simon roundtable muslimleague permanentsettlement ryotwari"
        " brahmosamaj aryasamaj prarthana portuguese dutch carnatic dynasty empire inscription stupa temple ancient medieval",
 "KHIS": "mysore mysuru wodeyar wadiyar hoysala chalukya rashtrakuta kadamba ganga vijayanagar hampi krishnadevaraya bahmani"
         " adilshah tipu haidar hyder kittur chennamma sangolli rayanna basava vachana sharana kanakadasa purandara pampa ranna"
         " ponna kuvempu bendre jnanpith unification ekikarana aluru keladi halmidi badami aihole pattadakal belur halebid"
         " shravanabelagola diwan mirzaismail visvesvaraya kempegowda chamaraja krishnaraja kannadawriter kannadapoet kannada",
 "POL": "constitution article amendment schedule fundamentalright directiveprinciple fundamentalduties preamble parliament"
        " loksabha rajyasabha vicepresident governor chiefminister primeminister speaker supremecourt highcourt judiciary"
        " electioncommission election comptroller attorneygeneral advocategeneral lokayukta lokpal publicservicecommission"
        " ordinance bill legislat cabinet writ emergency federal citizenship administration civilservice righttoinformation"
        " nhrc humanrights tribunal collegium",
 "ECO": "gdp inflation deflation rbi reservebank repo monetary fiscal budget tax gst bank nabard sebi niti planningcommission"
        " fiveyearplan poverty unemployment economic financecommission deficit currency fdi export import msme nationalincome"
        " grossvalue frbm loan mudra",
 "KECO": "karnatakabudget gsdp guarantee grihalakshmi gruhalakshmi shakti annabhagya gruhajyothi yuvanidhi ksheerabhagya"
         " kiadb investkarnataka karnataka'seconomy karnatakaeconomy industrialareas textile sericulture handloom janatha"
         " kmf nandini weavers coffee sugar industrialpolicyofkarnataka karnatakahumandevelopment nanjundappa ksiidc bhoochetana",
 "RD": "panchayat gramsabha gramasabha zillaparishad 73rd 74th mgnrega nrega rural cooperative co-operative self-helpgroup swachh"
       " jaljeevan awas municipal planninganddevelopment talukpanchayat urbanlocal balwantrai ashokmehta nazirsab yeshasvini amrut pesa",
 "LR": "landreform tenancy landtothetiller devarajurs landceiling inam havanur backwardclasses bonded untouchab devadasi landtribunal",
 "ST": "bhoomi sevasindhu e-governance egovernance kaveri2 nadakacheri sakala khajane kswan digilocker quantum e-office portal",
 "SOC": "society caste family marriage religion sociology women gender literacy rte righttoeducation asha icds anganwadi"
        " socialmovement threelanguage",
}
WORDS = {c: [w for w in KW[c].split() if w] for c in CATS}


def score(t):
    t = re.sub(r"\s+", "", t.lower())
    s = {c: sum(t.count(w.replace(" ", "")) for w in WORDS[c]) for c in CATS}
    nums = re.findall(r"\d+", re.sub(r"\(\d\)", "", t))
    small = [x for x in nums if not (len(x) == 4 and x[:2] in ("18", "19", "20"))]
    if len(small) >= 6:
        s["MA"] += 2
    # Karnataka context lifts a history/economy hit to the Karnataka version
    if "karnataka" in t:
        if s["HIS"] and not s["KHIS"]:
            s["KHIS"] += 1
        if s["ECO"] or s["GEO"] and re.search(r"industr|budget|scheme|economy", t):
            s["KECO"] += 2
    return s


def label(s):
    best = max(CATS, key=lambda c: s[c])
    return (best, s[best]) if s[best] else (None, 0)


def tag_paper(path):
    blocks = {int(k): v for k, v in extract(path).items()
              if not re.search(r"invigilator|omranswer|candidatemust|mandatorytoshade|strictlyprohibited", v.replace(" ", ""), re.I)}
    labs = {}
    for n in range(1, 101):
        labs[n] = label(score(blocks[n])) if n in blocks else ("UNK", 0)
    out = {n: labs[n][0] for n in labs}
    # untagged -> nearest tagged neighbours if they agree, else previous
    for n in range(1, 101):
        if out[n] is None:
            prev = next((out[k] for k in range(n - 1, 0, -1) if out[k] not in (None, "UNK")), None)
            nxt = next((out[k] for k in range(n + 1, 101) if out[k] not in (None, "UNK")), None)
            out[n] = prev if prev == nxt or nxt is None else (prev or nxt)
    # block smoothing: isolated weak label between two agreeing neighbours
    sm = dict(out)
    for n in range(2, 100):
        a, b = out[n - 1], out[n + 1]
        if a == b and a not in (None, "UNK") and out[n] != a and out[n] != "UNK" and labs[n][1] <= 1:
            sm[n] = a
    return sm, blocks


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    rows, detail = [], []
    for p in sys.argv[2:]:
        sm, blocks = tag_paper(p)
        cnt = {c: 0 for c in CATS + ["UNK"]}
        for n in range(1, 101):
            cnt[sm[n] or "UNK"] += 1
            detail.append([Path(p).stem, n, sm[n], re.sub(r"\s+", " ", blocks.get(n, ""))[:120]])
        rows.append([Path(p).stem] + [cnt[c] for c in CATS + ["UNK"]])
    with open(dest, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["paper"] + CATS + ["UNK"]); w.writerows(rows)
    with open(dest.with_suffix(".questions.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["paper", "q", "tag", "text"]] + detail)
    for r in rows:
        print("\t".join(map(str, r)))
