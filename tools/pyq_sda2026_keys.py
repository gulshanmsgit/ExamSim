"""Official KEA keys for the SDA (and SWD residential teacher / ESI pharmacy & nursing officer) exam of 26–27 Oct 2026, booklet
version A1 (the version of the downloaded papers sources/pyq/fda2026/sda26_gk_nhk_26oct.pdf and sda26_kec_27oct.pdf).
Source: KEA key published 28 Oct 2026 (cetonline.karnataka.gov.in/keawebentry456/swrtrpc2026/KEA_SWD_281026kannada.pdf) with the
revised keys of 4 Nov 2026 (…/kearpcrec2026/RPC_GK_KECkeakannada.pdf) applied: GK A1 Q3 4→3, Q39 1→3, Q55 4→2; KEC A1 Q7 3→1, Q65 1→4.
Answers are option numbers 1–4 as printed."""

GK_A1 = [int(c) for c in (
    "3242122224" "4343444232" "4232422331" "3114231312" "2233122311"
    "2414424234" "1421244423" "3312323224" "3433214234" "3113122213")]
KEC_A1 = [int(c) for c in (
    "2111233222" "1423232322" "2332122233" "1444333213" "1222322334"
    "3332333213" "4221142423" "2341322332" "4142424444" "3222442323")]
REVISED = {"GK": {3: 3, 39: 3, 55: 2}, "KEC": {7: 1, 65: 4}}
# the notice of 4 Nov also prints the 28 Oct answer of each revised question; check we read the table right
assert [GK_A1[q - 1] for q in (3, 39, 55)] == [4, 1, 4] and [KEC_A1[q - 1] for q in (7, 65)] == [3, 1]
for _k, _v in REVISED["GK"].items():
    GK_A1[_k - 1] = _v
for _k, _v in REVISED["KEC"].items():
    KEC_A1[_k - 1] = _v
assert len(GK_A1) == len(KEC_A1) == 100
