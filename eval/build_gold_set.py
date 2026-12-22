"""
Build eval/gold_set.csv: the questions we score retrieval with, and their correct articles.

Run from the project folder:  python eval/build_gold_set.py

Why the labels live in this file: each label is a decision someone made after reading the
article. Keeping them in one readable list makes them easy to review and to change, and the
script refuses to write the CSV if a label points to an article that doesn't exist.

Grades:
  2 = the article itself answers the question (or a full part of it)
  1 = related and useful, but not the answer
A question can have several grade-2 articles, because a law and its regulation often repeat
each other. What a question's grades say about it (column `answerable`):
  full    = at least one grade-2 article     -> used for Recall / MRR / nDCG
  partial = only grade-1 articles            -> reported separately
  none    = our 6 documents don't answer it  -> tests whether the system can say "I don't know"

Sources: human (written by Bartu without looking at the laws), faq_* (public FAQ pages),
llm_draft (written by Claude for topics the others left empty; reported separately because
an author who has read the articles may copy their wording).
"""
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "data" / "processed" / "articles.jsonl"
CANDIDATES = ROOT / "eval" / "faq_candidates.csv"
MY_QUESTIONS = ROOT / "eval" / "my_questions.txt"
OUT = ROOT / "eval" / "gold_set.csv"

DOCS = {"T": "ucret_teblig", "K": "kart_kanunu", "Y": "kart_yonetmelik",
        "B": "bankacilik_kanunu", "P": "kvkk", "C": "tuketici_kanunu"}

# Labels are written as "<doc letter><article number>:<grade>".

# --- Bartu's questions: line number in my_questions.txt -> labels
HUMAN = {
    1: "K17:1 K18:1",                                     # shops must accept cards; why a payment fails is not covered
    2: "B61:1",                                     # right to withdraw, notice periods; no daily-interest product
    3: "Y22:2 K9:2 Y17:1",
    4: "",                                          # instalment rules only cover credit cards
    5: "K26:2 Y20:2 Y22:1 Y17:1 K24:1 K8:1",
    6: "K9:1 Y22:1 B52:1 B144:1",                                # card limits only, nothing on loan conditions
    7: "K8:1 K9:1",                                 # card for a minor yes, monitoring spending no
    8: "K12:2 K15:2 Y23:2 K16:1 Y17:1",
    9: "B63:2 B106:2 B64:1 B107:1 B20:1 B109:1",
    10: "Y17:1 Y19:1",                              # contract must state how the rate is set; rate itself not given
}

# --- Selected FAQ questions: qid in faq_candidates.csv -> labels
FAQ = {
    # fees
    "Q001": "T11:2 C31:2", "Q002": "T9:2 T5:1 K13:1 Y24:1 Y17:1 Y19:1", "Q003": "T11:2", "Q004": "T11:2",
    "Q005": "T11:2", "Q007": "T10:2", "Q009": "T13:2", "Q011": "T10:2", "Q013": "T10:2",
    "Q014": "T12:2", "Q015": "T12:2", "Q016": "T14:2", "Q017": "T14:2", "Q018": "B42:2 T9:2 B76:1",
    # consumer credit
    "Q037": "C22:2", "Q039": "C29:2 C38:1", "Q040": "C29:2 C38:1 C6:1", "Q041": "T10:2 C4:1 T6:1",
    "Q042": "C31:2 T10:2 C39:1", "Q043": "C28:2 C34:1", "Q044": "C24:2", "Q045": "C49:2 C24:2",
    "Q048": "T6:2 C4:1 T10:1 T11:1 T12:1 T13:1 T14:1 T15:1", "Q049": "C27:2 C37:1", "Q050": "C30:2 C35:1", "Q051": "C30:2 C35:1",
    "Q054": "K12:2 K15:2 Y23:2 K16:1 Y17:1 K11:1",
    # deposits and complaints
    "Q024": "K11:1 C68:1 B76:1 B80:1", "Q028": "B62:2", "Q030": "B63:2 B64:1 B106:1 B111:1", "Q033": "B61:2 B3:1",
    # credit cards
    "Q062": "K26:1 K13:1 Y17:1 Y24:1 Y19:1", "Q063": "K26:2 Y20:2 K9:2 Y17:1",
    "Q065": "K16:2 K12:1 Y23:1 Y17:1", "Q066": "K10:2 Y19:2",
    # personal data
    "Q079": "P3:2", "Q088": "P3:2", "Q090": "", "Q101": "P5:2 P6:1 P4:1", "Q109": "P7:2 P11:1", "Q113": "P10:2 P28:1",
    "Q115": "P11:2 P28:1", "Q120": "P13:2", "Q121": "P13:2", "Q125": "P14:2 P13:1", "Q128": "P14:2 P11:2",
    "Q134": "P15:2",
    # disputes over derivatives: who settles customer disputes is covered, derivatives are not
    "Q019": "B80:1 C68:1",
    # not answered by our documents
    "Q026": "", "Q032": "", "Q034": "", "Q059": "", "Q060": "", "Q061": "",
}

# --- Drafts for topics that were still empty, worded without the articles' key terms
DRAFTS = [
    ("Bankada çalışan bir tanıdığım hesabımda ne kadar para olduğunu başkasına söyleyebilir mi?", "B73:2 P12:1 B159:1 K31:1"),
    ("Hiç istemediğim halde banka bana kredi kartı yollayabilir mi?", "K8:2 Y21:2"),
    ("Dükkan kartla ödeyince benden fazladan para istedi, buna hakkı var mı?", "K17:2"),
    ("Ekstremde tanımadığım bir harcama var, ne zamana kadar karşı çıkabilirim?", "K11:2 K16:1 K12:1"),
    ("Kartımın en az ödenmesi gereken kısmını aylarca yatırmazsam kartıma ne olur?", "K8:2 Y22:2 K26:1 Y20:1"),
    ("Kredi kartımı kapattırmak istiyorum, banka bunu kaç gün içinde yapmak zorunda?", "Y18:2 K25:1 T11:1"),
    ("Banka kartımın faizini yükseltirse bana önceden söylemesi gerekir mi?", "K25:2 Y18:2 Y17:2"),
    ("Bankadan arayıp kampanya anlattılar, hakkımda hangi bilgileri tuttuklarını sorabilir miyim?", "P11:2 P13:1 P10:1"),
    ("Banka benim bilgilerimi bana sormadan başka bir şirkete verebilir mi?", "B73:2 P8:2 P5:1 Y21:1 K23:1 K31:1"),
    ("Kredi taksitimi bir ay geciktirdim, banka hemen bütün borcu isteyebilir mi?", "C28:2 C34:1"),
    ("Ev kredimi zamanından önce bitirirsem banka benden ceza alır mı?", "C37:2 T10:2 C27:1"),
    ("İmzaladığım kredi kağıtlarının bir kopyasını bankadan alabilir miyim?", "B76:2 T9:2 C4:1 T5:1 C49:1 K24:1"),
    ("Bankanın sistemi hacklenir de bilgilerim sızarsa bana haber vermek zorundalar mı?", "P12:2"),
    ("Bankayla anlaşamadım, mahkemeye gitmeden nereye başvurabilirim?", "C68:2 C66:2 C73/A:2 B80:2 C70:1 K44:1"),
]


DEV_SHARE = 0.4
SEED = 42


def add_split(rows: list[dict]) -> None:
    """
    Mark each question as dev or test.
    We try out settings on dev and report the final numbers on test. Choosing settings on the
    same questions we report would make the system look better than it is. The draw is random
    but repeatable (fixed seed), and done within each group of source and answerability so
    both halves contain every kind of question.
    """
    rng = random.Random(SEED)
    groups = {}
    for r in rows:
        groups.setdefault((r["source"].split("_")[0], r["answerable"]), []).append(r)
    for key in sorted(groups):
        members = groups[key]
        rng.shuffle(members)
        n_dev = round(len(members) * DEV_SHARE)
        for i, r in enumerate(members):
            r["split"] = "dev" if i < n_dev else "test"


def parse_labels(text: str) -> dict[str, int]:
    labels = {}
    for item in text.split():
        ref, grade = item.split(":")
        labels[f"{DOCS[ref[0]]}|Madde {ref[1:]}"] = int(grade)
    return labels


def main() -> None:
    with open(ARTICLES, encoding="utf-8") as f:
        in_force = {f"{a['doc_id']}|{a['article']}" for a in map(json.loads, f) if not a["is_repealed"]}
    with open(CANDIDATES, encoding="utf-8") as f:
        faq = {r["qid"]: r for r in csv.DictReader(f)}
    mine = [q for q in MY_QUESTIONS.read_text(encoding="utf-8").splitlines() if q.strip()]
    if len(mine) != len(HUMAN):
        sys.exit(f"my_questions.txt has {len(mine)} questions, HUMAN has labels for {len(HUMAN)}")

    items = [("human", f"my_questions#{i}", mine[i - 1], labels) for i, labels in HUMAN.items()]
    items += [(faq[q]["source"], q, faq[q]["question"], labels) for q, labels in FAQ.items()]
    items += [("llm_draft", f"draft#{i}", q, labels) for i, (q, labels) in enumerate(DRAFTS, 1)]

    rows, errors = [], []
    for n, (source, ref, question, text) in enumerate(items, 1):
        labels = parse_labels(text)
        errors += [f"{ref}: {a} is not an article in force" for a in labels if a not in in_force]
        grades = labels.values()
        rows.append({
            "gid": f"G{n:03d}", "question": question, "source": source, "source_ref": ref,
            "answerable": "full" if 2 in grades else "partial" if grades else "none",
            "labels": ";".join(f"{a}={g}" for a, g in labels.items()),
        })
    questions = [r["question"] for r in rows]
    errors += [f"duplicate question: {q}" for q, c in Counter(questions).items() if c > 1]
    if errors:
        sys.exit("Fix the labels first:\n  " + "\n  ".join(errors))

    add_split(rows)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    print(f"{len(rows)} questions -> {OUT}")
    print("answerable:", dict(Counter(r["answerable"] for r in rows)))
    print("split     :", dict(Counter(r["split"] for r in rows)),
          "| full only:", dict(Counter(r["split"] for r in rows if r["answerable"] == "full")))
    print("source    :", dict(Counter(r["source"].replace("faq_banka_", "faq_").split("_")[0] for r in rows)))
    docs = Counter(d for r in rows for d in {l.split("|")[0] for l in r["labels"].split(";") if l.endswith("=2")})
    print("questions answered per document:", dict(docs.most_common()))


if __name__ == "__main__":
    main()
