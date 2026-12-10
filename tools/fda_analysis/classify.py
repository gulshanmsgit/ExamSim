"""Keyword classifier for KEA GK (Paper 1) and KEC (Paper 2) questions.
Text is lower-cased with spaces removed (OCR glues words). First matching rule wins, so order = priority.
Usage: python -I classify.py out.json paper1.txt [paper2.txt ...]   (ocr drafts)"""
import json, re, sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from extract_q import extract

P1 = [
 ("Mental ability / SSLC maths", r"seriesof|nextnumber|missingnumber|whichnumber|ratio|percent|average|simpleinterest|compoundinterest|profit|loss|speed|km/h|train|clock|calendar|codedas|coding|codelanguage|isrelatedto|analog|oddoneout|blood relat|bloodrelat|mother|brother|sister|facing|direction|north.*turn|venn|syllogism|statements?:.*conclusion|conclusions|arrange.*ascending|lcm|hcf|squareroot|\d+\s*[x×+\-÷/]\s*\d+=|dice|cube|mirrorimage|seating|sitting|rank|howmanytriangles|ages?of|yearsago|workalone|pipe|probability|area|perimeter|volume|digit|divisible|sumof|equation|value of x|valueofx|age"),
 ("Rural dev / Panchayat Raj / co-operatives", r"panchayat|grampanchayat|gramasabha|gramsabha|zillaparishad|zilla|talukpanchayat|73rd|74th|nrega|mgnrega|rural|cooperative|co-operative|self-helpgroup|shg|swachh|jaljeevan|pmay|awas|localbod|municipal|urbanlocal|balwantrai|ashokmehta|nazirsab|lrd|ruraldevelopment"),
 ("Land reforms & social change (Karnataka)", r"landreform|landreforms|tenancy|landtothetiller|devarajurs|landceiling|inamabolition|havanur|backwardclasses?commission|reservation|millercommittee|venkataswamy|chinnappareddy|bonded|untouchab|devadasi|manualscaveng|socialchange|bhoodan|landtribunal"),
 ("S&T in governance (Karnataka)", r"bhoomi|sevasindhu|e-governance|egovernance|kaveri(portal|software)|nadakacheri|atalji|e-procurement|eprocurement|k-?swan|kswan|bangaloreone|karnatakaone|digilocker|aadhaar|upi|digitalindia|e-office|eoffice|sakala|khajane|ehrms|grievance|cyber|artificialintelligence|blockchain|startup|itpolicy|elevate|ksdc|biotech|kgis|spaceapplication|beml"),
 ("Environment & ecology", r"environment|pollution|climate|globalwarming|greenhouse|ozone|biodiversity|wildlife|sanctuary|nationalpark|tigerreserve|forest|ecolog|ramsar|wetland|carbon|emission|renewable|solar|wind energy|windenergy|appikocalled|appiko|chipko|westernghats|gadgil|kasturirangan|wastemanagement|plastic|elephantcorridor|mangrove|endangered|iucn|copd|cop2|cop3|unfccc|desertif|drought|disaster|flood|landslide|earthquake"),
 ("Karnataka economy", r"karnatakabudget|gsdp|karnataka.*(economy|budget|percapita|revenue|gdp|industr|export)|grihalakshmi|gruhalakshmi|guarantee|shakti|annabhagya|gruhajyothi|gruhajyoti|yuvanidhi|krishibhagya|sugarcane|coffee|silk|sericulture|apmc|kiadb|investkarnataka|kudremukh|ironore|mysorepaints|ksdl|kmf|nandini"),
 ("Indian economy", r"gdp|inflation|rbi|reservebank|repo|monetary|fiscal|budget|tax|gst|bank|nabard|sebi|niti|planningcommission|fiveyearplan|poverty|unemployment|economic|economy|financecommission|deficit|currency|stockexchange|fdi|export|import|msme|sensex|nifty"),
 ("Constitution & polity / public admin", r"constitution|article\d|article|amendment|schedule|fundamentalright|directiveprinciple|fundamentalduties|preamble|parliament|loksabha|rajyasabha|president|vice-?president|governor|chiefminister|primeminister|speaker|supremecourt|highcourt|judiciary|judge|electioncommission|election|cag|comptroller|attorneygeneral|advocategeneral|lokayukta|lokpal|upsc|kpsc|publicservicecommission|ordinance|bill|legislat|council|cabinet|minister|writ|habeas|emergency|federal|union|citizenship|administration|bureaucra|civilservice|rti|righttoinformation|ombudsman|governance|civilsociety|democra|policy|delimitation|antidefection|panchsheel"),
 ("Karnataka history & culture", r"karnataka|mysore|mysuru|wodeyar|wadiyar|hoysala|chalukya|rashtrakuta|kadamba|ganga|vijayanagara|hampi|krishnadevaraya|bahmani|adilshah|tipu|haidar|hyder|kittur|chennamma|sangolli|rayanna|basava|vachana|sharana|kanakadasa|purandara|pampa|ranna|ponna|kuvempu|bendre|karanth|masti|jnanpith|unification|ekikarana|aluru|keladi|nayaka|halmidi|badami|aihole|pattadakal|belur|halebidu|shravanabelagola|gommata|mangaluru|mangalore|dharwad|bidar|kalaburagi|gulbarga|ballari|bellary|kodagu|coorg|yakshagana|dasara|mirzaismail|visvesvaraya|vishweshwaraya|sheshadri|seshadri|diwan|kannada|kempegowda|chamaraja|krishnaraja|sultan|channapatna|udupi|madhwa|ramanuja|shankaracharya"),
 ("Indian history", r"harappa|indus|vedic|rigveda|maurya|ashoka|gupta|kushana|buddha|buddhis|jain|mahavira|sangam|chola|pallava|pandya|sultanate|khalji|tughlaq|lodi|mughal|akbar|babur|aurangzeb|shivaji|maratha|british|eastindia|governor-?general|viceroy|cornwallis|dalhousie|wellesley|1857|revolt|congress|gandhi|nehru|tilak|gokhale|bose|ambedkar|bhagatsingh|jallianwala|swadeshi|noncooperation|civildisobedience|quitindia|partition|independence|freedomstruggle|freedommovement|dandi|khilafat|simon|roundtable|muslimleague|permanentsettlement|ryotwari|mahalwari|brahmosamaj|aryasamaj|reform|sati|rajaram|vivekananda|dynasty|empire|king|ruler|battle|inscription|temple|fort|ancient|medieval|century|historian"),
 ("Geography", r"river|mountain|plateau|ghats|peak|lake|dam|reservoir|soil|monsoon|rainfall|climate|latitude|longitude|tropic|equator|ocean|sea|island|strait|gulf|desert|continent|state of|capital|border|district|population|census|crop|irrigation|mineral|mine|coal|gold|ironore|port|harbour|waterfall|jog|cauvery|kaveri|krishna|tungabhadra|godavari|ganga|himalaya|deccan|coast|planet|solarsystem|earth|atmosphere|layer|volcano|rock|cyclone|wind|tide|time ?zone|meridian|map"),
 ("General science", r"vitamin|protein|disease|virus|bacteria|vaccine|blood|heart|kidney|liver|cell|gene|dna|chromosome|hormone|enzyme|plant|photosynthesis|animal|organ|human|body|health|nutrition|deficiency|acid|base|salt|metal|element|compound|chemical|reaction|oxygen|carbon|hydrogen|nitrogen|gas|atom|molecule|electron|ph |ph\d|force|energy|work|power|velocity|acceleration|mass|weight|gravity|newton|light|lens|mirror|refraction|reflection|sound|wave|frequency|electric|current|voltage|resistance|magnet|heat|temperature|pressure|density|physics|chemistry|biology|isro|satellite|rocket|chandrayaan|gaganyaan|aditya|nuclear|radio|laser|scien"),
 ("Current affairs", r"202[3-7]|recently|recent|award|prize|winner|won|olympic|worldcup|championship|tournament|cricket|summit|g20|brics|scheme|yojana|mission|launched|appointed|chiefjustice|ranking|index|report|festival|celebrat|theme|day is|dayis|observed|bharatratna|padma|nobel|booker"),
 ("Social science / society", r"society|social|caste|tribe|family|marriage|religion|culture|sociology|women|gender|child|education|literacy|ngo|humanrights|minorit|dalit|reformer"),
]

P2_COMP = [
 ("Shortcut keys", r"ctrl|alt\+|shift\+|shortcut|f\d\b|function key|functionkey"),
 ("MS Excel / spreadsheet", r"excel|spreadsheet|cell|formula|=sum|sum\(|vlookup|worksheet|workbook|chart|pivot|column|row"),
 ("MS Word / word processing", r"msword|word processor|wordprocessor|mailmerge|document|font|paragraph|header|footer|margin|indent|spellcheck|thesaurus|bold|italic|underline|alignment|pagebreak|wordart|clipart"),
 ("PowerPoint / presentation", r"powerpoint|slide|presentation|animation|transition|slideshow"),
 ("Internet, e-mail & web", r"internet|email|e-mail|web|browser|url|http|www|html|domain|search engine|searchengine|download|upload|website|cc|bcc|inbox|attachment|cloud|social media|socialmedia"),
 ("Networking", r"network|lan|wan|man\b|topology|router|switch|hub|modem|protocol|tcp|ip address|ipaddress|wifi|wi-fi|bluetooth|ethernet|bandwidth|osi"),
 ("Cyber security", r"virus|malware|worm|trojan|phishing|hacker|hacking|firewall|antivirus|password|spam|cyber|encryption|ransomware|spyware|security"),
 ("Number systems & data units", r"binary|decimal|octal|hexadecimal|bit|byte|kilobyte|megabyte|gigabyte|terabyte|nibble|ascii|unicode|base"),
 ("Operating system / software", r"operatingsystem|operating system|windows|linux|unix|dos|software|application|utility|driver|file|folder|desktop|icon|taskbar|recyclebin|compiler|interpreter|program|language|booting|boot"),
 ("Hardware, memory & devices", r"cpu|processor|alu|memory|ram|rom|cache|harddisk|hard disk|storage|input|output|keyboard|mouse|monitor|printer|scanner|device|motherboard|register|disk|pendrive|ssd|hardware|generation|supercomputer|mainframe|chip|transistor|vacuumtube"),
 ("Abbreviations / general computer", r"standsfor|stands for|fullform|full form|abbreviation|computer|father of|fatherof|database|dbms|ai\b|artificial"),
]
P2_ENG = [
 ("Synonyms", r"synonym|similarmeaning|samemeaning|nearestinmeaning|nearest in meaning|meaningof"),
 ("Antonyms", r"antonym|opposite"),
 ("Idioms & phrases", r"idiom|phrase|meaningoftheidiom"),
 ("One-word substitution", r"oneword|one word|singleword|substitut"),
 ("Spelling", r"spelling|spelt|correctlyspelt|misspelt"),
 ("Error spotting / correction", r"error|incorrect part|incorrectpart|errorpart|grammaticallycorrect|correctsentence|improvement|improve"),
 ("Voice", r"passive|active voice|activevoice|voice"),
 ("Reported speech", r"indirect|direct speech|directspeech|narration|reported"),
 ("Sentence arrangement", r"rearrange|arrange|jumbled|sequence|parajumble"),
 ("Comprehension", r"passage|comprehension|accordingtothe|author"),
 ("Prepositions / articles / conjunctions", r"preposition|article|conjunction|\bthe\b|blank.*(in|on|at|of)"),
 ("Tenses / verbs / fill-in grammar", r"tense|verb|fillin|fill in|blank|_+|choose the correct|choosethecorrect|suitableword|appropriate"),
]
COMP_HINT = r"computer|ctrl|excel|msword|powerpoint|internet|email|e-mail|binary|byte|cpu|ram\b|rom\b|software|hardware|virus|network|keyboard|mouse|printer|operatingsystem|windows|browser|url|html|database|spreadsheet|slide|bit\b|memory|storage|pendrive|modem|router|cyber|password|wordprocessor|shortcut|monitor|scanner|linux|file|folder|icon|desktop"


def norm(t):
    return re.sub(r"\s+", "", t.lower())


def first(rules, t, default):
    for name, rx in rules:
        if re.search(rx.replace(" ", ""), t):
            return name
    return default


def clean_blocks(path):
    b = extract(path)
    return {int(k): v for k, v in b.items() if not re.search(r"invigilator|omranswer|candidatemust|admission ?ticket", v.replace(" ", ""), re.I)}


def classify_paper(path, kind):
    b = clean_blocks(path)
    out = {}
    for n in range(1, 101):
        if n not in b:
            out[n] = ("Kannada (no English text)" if kind == "kec" else "UNREAD", "")
            continue
        t = norm(b[n])
        if kind == "gk":
            out[n] = (first(P1, t, "UNCLASSIFIED"), b[n][:140])
        else:
            if re.search(COMP_HINT, t):
                out[n] = ("Computer: " + first(P2_COMP, t, "other"), b[n][:140])
            else:
                out[n] = ("English: " + first(P2_ENG, t, "other"), b[n][:140])
    return out


if __name__ == "__main__":
    res = {}
    for p in sys.argv[2:]:
        kind = "kec" if re.search(r"kec|p2_|_p2", Path(p).stem, re.I) else "gk"
        res[Path(p).stem] = {"kind": kind, "q": classify_paper(p, kind)}
    Path(sys.argv[1]).write_text(json.dumps(res, ensure_ascii=True, indent=0), encoding="utf-8")
    for stem, r in res.items():
        c = collections.Counter(v[0] for v in r["q"].values())
        print(stem, r["kind"], dict(c.most_common()))
