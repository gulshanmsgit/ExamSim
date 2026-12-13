"""FDA / SDA 2027 (KEA Group-C) subjects – owner's request, 10 Dec 2026 (analysis and plan: FDA_PLAN.md).

Paper 1 (General Knowledge) has the same 15 syllabus items as KRIES Paper 1, in the same order, so each FDA subject
'P1 · FDA <letter> – …' pulls every set of the matching KRIES subject (packs/p1-kries-<letter>.json). The subjects are
named "FDA" because the app keeps exams apart by name (anything called KRIES is shown only in KRIES mode).

Paper 2 is always 35 Kannada + 35 English + 30 Computer questions. Its three subjects pull the GPSTR General Kannada,
General English and Computer Literacy sets, add the real KEA Kannada-English-Computer questions (pyq-p1.json: Q1–35
Kannada, Q36–70 English, Q71–100 Computer) and new topics for what KEA asks and GPSTR did not cover
(modules p2_fda_kan.py, p2_fda_eng.py, p2_fda_comp.py).

Pulled sets keep their questions exactly (option order included); repeats across packs are by design (check_packs
exempts p1-fda-* and p2-fda-*). Plan IDs: P1-F<letter>-NN, P2-FK-NN (Kannada), P2-FE-NN (English), P2-FC-NN (Computer).
Used by build_fda.py (writes the packs), build_subject.py / check_packs.py (EXTRA_SUBJECTS) and make_fda_plan.py."""
import kries_p1

P1_GROUP = "② FDA Paper 1 · General Knowledge"
P2_GROUP = "② FDA Paper 2 · Kannada, English, Computer"

# Share of the 100 Paper-1 questions per item, from 10 KEA Group-C GK papers (FDA_PLAN.md §3); used for weights and hours
P1_SHARE = {"A": 0.13, "B": 0.14, "C": 0.10, "D": 0.06, "E": 0.02, "F": 0.16, "G": 0.09, "H": 0.05, "I": 0.03, "J": 0.01,
            "K": 0.02, "L": 0.05, "M": 0.01, "N": 0.04, "O": 0.07}


def p1_name(letter):
    return kries_p1.LETTERS[letter][0].replace("KRIES", "FDA", 1)


def p1_priority(letter):
    s = P1_SHARE[letter]
    return "High" if s >= 0.09 else "Medium" if s >= 0.04 else "Low"


# Paper 2: (key, subject, icon, official marks, [(topic, coverage, priority, hours, pulls, module)])
# pulls: [(pack file, source topic)] – all sets of that topic; module: new sets written for FDA (TOPICS key = topic)
KAN = "P2 · FDA – General Kannada (ಸಾಮಾನ್ಯ ಕನ್ನಡ)"
ENG = "P2 · FDA – General English"
COMP = "P2 · FDA – Computer Knowledge"
_K = "p1-kannada-complete.json"
_E = "p1-eng.json"
_C = "p1-cl.json"
P2_SUBJECTS = [
    ("K", KAN, "ಕ", 35, [
        ("ಕನ್ನಡ ವರ್ಣಮಾಲೆ", "Alphabet, gunitakshara, ottakshara, uchcharana sthana (≈3 Q)", "High", 1.0, [(_K, "ಕನ್ನಡ ವರ್ಣಮಾಲೆ")]),
        ("ನಾಮಪದ ಮತ್ತು ಸರ್ವನಾಮ", "Parts of speech – nouns and pronouns (part of ≈7 Q)", "High", 0.75, [(_K, "ನಾಮಪದ ಮತ್ತು ಸರ್ವನಾಮ")]),
        ("ಕ್ರಿಯಾಪದ", "Verbs, tenses, dhatus and their meanings (part of ≈7 Q)", "High", 0.75, [(_K, "ಕ್ರಿಯಾಪದ")]),
        ("ಅವ್ಯಯ", "Avyaya and its kinds (part of ≈7 Q)", "Medium", 0.5, [(_K, "ಅವ್ಯಯ")]),
        ("ಲಿಂಗ, ವಚನ ಮತ್ತು ವಿಭಕ್ತಿ", "Gender, number, case suffixes and karaka (≈3 Q)", "High", 0.75, [(_K, "ಲಿಂಗ, ವಚನ ಮತ್ತು ವಿಭಕ್ತಿ")]),
        ("ಸಂಧಿಗಳು", "Kannada and Sanskrit sandhi (≈2 Q)", "High", 0.75, [(_K, "ಸಂಧಿಗಳು")]),
        ("ಸಮಾಸಗಳು", "Samasa and vigraha vakya", "Medium", 0.5, [(_K, "ಸಮಾಸಗಳು")]),
        ("ಕೃದಂತ ಮತ್ತು ತದ್ಧಿತಾಂತ", "Krudanta and taddhitanta", "Medium", 0.5, [(_K, "ಕೃದಂತ ಮತ್ತು ತದ್ಧಿತಾಂತ")]),
        ("ದ್ವಿರುಕ್ತಿ, ಜೋಡುನುಡಿ, ನುಡಿಗಟ್ಟು, ಗಾದೆ", "Dviruktti, jodunudi, idioms and proverbs (≈4 Q)", "High", 0.75,
         [(_K, "ದ್ವಿರುಕ್ತಿ, ಜೋಡುನುಡಿ, ನುಡಿಗಟ್ಟು, ಗಾದೆ")]),
        ("ವಾಕ್ಯ ರಚನೆ", "Sentence types and correct sentences", "Medium", 0.5, [(_K, "ವಾಕ್ಯ ರಚನೆ")]),
        ("ಲೇಖನ ಚಿಹ್ನೆಗಳು", "Punctuation marks (≈1 Q)", "Medium", 0.5, [(_K, "ಲೇಖನ ಚಿಹ್ನೆಗಳು")]),
        ("ಪದಗಳ ಅರ್ಥ ಮತ್ತು ಶುದ್ಧರೂಪ", "Word meanings and correct spelling (≈2 Q)", "High", 0.5, [(_K, "ಪದಗಳ ಅರ್ಥ ಮತ್ತು ಶುದ್ಧರೂಪ")]),
        ("ತತ್ಸಮ-ತದ್ಭವ, ಅನ್ಯದೇಶ್ಯ", "Tatsama–tadbhava and loan words", "Medium", 0.5, [(_K, "ತತ್ಸಮ-ತದ್ಭವ, ಅನ್ಯದೇಶ್ಯ")]),
        ("ಗ್ರಾಮ್ಯ ಮತ್ತು ಗ್ರಾಂಥಿಕ ರೂಪಗಳು", "Colloquial and standard forms (≈2 Q)", "High", 0.5, [(_K, "ಗ್ರಾಮ್ಯ ಮತ್ತು ಗ್ರಾಂಥಿಕ ರೂಪಗಳು")]),
        ("ಛಂದಸ್ಸು ಮತ್ತು ಅಲಂಕಾರ", "Prasa, chandassu basics and alankara (≈2 Q)", "Medium", 0.5, [(_K, "ಛಂದಸ್ಸು ಮತ್ತು ಅಲಂಕಾರ")]),
        ("ಪ್ರಯೋಗ, ಅನುವಾದ, ಕ್ರಮ ಜೋಡಣೆ ಮತ್ತು ಪತ್ರ ಲೇಖನ", "KEA-style items: kartari–karmani prayoga, English→Kannada words and proverbs, "
         "sentence and poem-line order, Kannada numerals, letter salutations, artha vyatyasa (≈8 Q)", "High", 1.0, []),
        ("ಮಾದರಿ ಪರೀಕ್ಷೆಗಳು – ಸಾಮಾನ್ಯ ಕನ್ನಡ", "Mixed General Kannada tests", "Medium", 0.75, [("p1-kannada-mocks.json", "ಮಾದರಿ ಪರೀಕ್ಷೆಗಳು (Mock tests)")]),
    ]),
    ("E", ENG, "📝", 35, [
        ("Vocabulary – Synonyms, Antonyms, One-Word Substitution and Spelling", "Synonyms, antonyms, one-word substitution, spelling, "
         "homonyms (≈11 Q, the biggest English block)", "High", 1.25, []),
        ("Parts of Speech", "Nouns, pronouns, adjectives, verbs, adverbs, conjunctions, interjections", "High", 0.75, [(_E, "Parts of Speech")]),
        ("Articles, Prepositions and Error Spotting", "Articles, prepositions, subject–verb agreement, spotting the error (≈4 Q)", "High", 0.75, []),
        ("Verbs – Tense, Time and Aspect", "Tenses (≈2 Q)", "High", 0.75, [(_E, "Verbs – Tense, Time and Aspect")]),
        ("Auxiliaries and Modals", "Be/have/do and modals", "Medium", 0.5, [(_E, "Auxiliaries and Modals")]),
        ("Phrasal Verbs / Idioms", "Phrasal verbs, idioms and phrases (part of vocabulary)", "High", 0.75, [(_E, "Phrasal Verbs / Idioms")]),
        ("Transformation – Degrees of Comparison", "Degrees of comparison", "Medium", 0.5, [(_E, "Transformation – Degrees of Comparison")]),
        ("Transformation – Active / Passive Voice", "Voice (≈1–2 Q)", "Medium", 0.5, [(_E, "Transformation – Active / Passive Voice")]),
        ("Transformation – Reported Speech", "Reported speech (≈1 Q)", "Medium", 0.5, [(_E, "Transformation – Reported Speech")]),
        ("Transformation – Types of Sentences", "Sentence types and question tags", "Medium", 0.5, [(_E, "Transformation – Types of Sentences")]),
        ("Transformation – Clauses", "Clauses; simple, compound and complex sentences", "Low", 0.5, [(_E, "Transformation – Clauses")]),
        ("Punctuation", "Punctuation (≈1 Q)", "Medium", 0.5, [(_E, "Punctuation")]),
        ("Sentence Rearrangement, Cloze and Figures of Speech", "Jumbled sentences, cloze, figures of speech (≈3 Q)", "High", 0.75, []),
        ("Comprehension Passages", "Reading a short passage (≈2 Q)", "Medium", 0.5, [(_E, "Comprehension Passages")]),
    ]),
    ("C", COMP, "💻", 30, [
        ("Unit 1 – Introduction to Computer", "Generations, types, hardware and software (≈3 Q)", "High", 0.75, [(_C, "Unit 1 – Introduction to Computer")]),
        ("Number Systems, Logic Gates and Memory", "Binary/octal/hexadecimal, logic gates, memory units and storage (≈3 Q)", "High", 0.75, []),
        ("Unit 2 – Operating Systems", "OS functions and types, Windows", "High", 0.5, [(_C, "Unit 2 – Operating Systems")]),
        ("Unit 2 – Window Settings & Advanced Windows", "Control Panel, menus, Windows shortcuts", "Medium", 0.5, [(_C, "Unit 2 – Window Settings & Advanced Windows")]),
        ("Unit 3 – MS Office (Word)", "MS Word (part of ≈5 Q on Office)", "High", 0.5, [(_C, "Unit 3 – MS Office (Word)")]),
        ("Unit 3 – MS Excel", "MS Excel – formulas, functions, charts", "High", 0.5, [(_C, "Unit 3 – MS Excel")]),
        ("Unit 3 – MS PowerPoint", "PowerPoint", "Medium", 0.5, [(_C, "Unit 3 – MS PowerPoint")]),
        ("Unit 3 – MS Paint", "Paint", "Low", 0.25, [(_C, "Unit 3 – MS Paint")]),
        ("Unit 3 – Google Platform", "Google Classroom, Forms, Drive, Docs", "Medium", 0.5, [(_C, "Unit 3 – Google Platform")]),
        ("Shortcut Keys, Function Keys and Abbreviations", "Keyboard shortcuts in Windows and Office, function keys, computer abbreviations", "High", 0.75, []),
        ("DBMS, Software and Programming Basics", "Databases and SQL basics, software types, programming languages, ERP and cloud (≈2 Q)", "Medium", 0.75, []),
        ("Unit 4 – Internet Basics", "Internet, WWW, browsers, networks (≈5 Q with e-mail)", "High", 0.5, [(_C, "Unit 4 – Internet Basics")]),
        ("Unit 4 – E-mail", "E-mail", "Medium", 0.5, [(_C, "Unit 4 – E-mail")]),
        ("Unit 5 – Nudi Software & Baraha", "Nudi and Baraha – asked in most KEA papers", "High", 0.5, [(_C, "Unit 5 – Nudi Software & Baraha")]),
        ("Unit 6 – Artificial Intelligence", "AI basics and tools", "Medium", 0.5, [(_C, "Unit 6 – Artificial Intelligence")]),
        ("Unit 6 – Cyber Security", "Viruses, malware, safe use (≈1–2 Q)", "Medium", 0.5, [(_C, "Unit 6 – Cyber Security")]),
        ("Unit 6 – Cyber Law", "IT Act 2000, cyber crime", "Medium", 0.5, [(_C, "Unit 6 – Cyber Law")]),
    ]),
]
P2_PYQ = {"K": ("KEA Previous-Year Questions – Kannada", 1, 35), "E": ("KEA Previous-Year Questions – English", 36, 70),
          "C": ("KEA Previous-Year Questions – Computer", 71, 100)}
P2_MODULES = {"K": "p2_fda_kan", "E": "p2_fda_eng", "C": "p2_fda_comp"}
P2_BY_KEY = {k: (name, icon, marks, topics) for k, name, icon, marks, topics in P2_SUBJECTS}


def p2_topic_names(k):
    return [t[0] for t in P2_BY_KEY[k][3]] + [P2_PYQ[k][0]]


def p1_plan_ids(letter):
    return {t: f"P1-F{letter}-{i:02d}" for i, t in enumerate(kries_p1.topic_names(letter), 1)}


def p2_plan_ids(k):
    return {t: f"P2-F{k}-{i:02d}" for i, t in enumerate(p2_topic_names(k), 1)}


def extra_subjects():
    """EXTRA_SUBJECTS entries (build_subject.py / check_packs.py): names, plan IDs, any set size."""
    out = {}
    for letter, *_ in kries_p1.SUBJECTS:
        out[p1_name(letter)] = {"icon": kries_p1.LETTERS[letter][1], "topics": kries_p1.topic_names(letter), "plan": p1_plan_ids(letter),
                                "sizes": {}, "size": 20, "anysize": True, "group": P1_GROUP}
    for k, name, icon, _m, _t in P2_SUBJECTS:
        out[name] = {"icon": icon, "topics": p2_topic_names(k), "plan": p2_plan_ids(k), "sizes": {}, "size": 20, "anysize": True, "group": P2_GROUP}
    out["FDA Full Mock Papers"] = {"icon": "📝", "topics": ["Paper 1 – Real KEA Papers", "Paper 2 – Real KEA Papers", "Paper 1 – FDA Mock Tests",
                                                         "Paper 2 – FDA Mock Tests",
                                                         "Paper 2 – Practice Papers (new KEA-pattern questions)"], "sizes": {}, "size": 100, "anysize": True,
                                   "group": "④ FDA full mock papers"}  # tools/build_fda_mocks.py
    return out


def pack_keys():
    return [f"p1-fda-{l.lower()}" for l, *_ in kries_p1.SUBJECTS] + [f"p2-fda-{k.lower()}" for k, *_ in P2_SUBJECTS]
