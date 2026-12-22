"""
Build eval/faq_candidates.csv from the FAQ questions in faq_sources.py.

Run from the project folder:  python eval/build_faq_candidates.py

Steps:
1. Remove duplicates. Rule: two questions are duplicates when the same article passage fully
   answers both. Decided by reading (MERGES below), because text similarity got it wrong both
   ways: near-identical wording can ask opposite things ("otomatik" vs "otomatik olmayan"
   processing) and true duplicates can share few words (BDDK vs Ministry "hesap işletim ücreti").
2. Tag each question: topic, a rough guess whether our 6 documents answer it, and whether it
   fits our scenario (a bank customer or employee asking).
3. Add an automatic keyword hint: the 2 articles that share the most words with the question.
   This is only a starting point for labeling, NOT a label.
"""
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from faq_sources import SOURCES, KVKK, KVKK_100
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "data" / "processed" / "articles.jsonl"
OUT = ROOT / "eval" / "faq_candidates.csv"

# --- Duplicates: decided by reading, rule = the same article passage fully answers both.
# kept -> [merged]
MERGES = {
    "faq_bddk_ucret#2":  ["faq_bddk_ucret#1", "faq_ticaret#6"],   # aidatsız kart (Tebliğ m.11/1)
    "faq_bddk_ucret#10": ["faq_ticaret#17"],                       # hesap işletim ücreti (m.13)
    "faq_ticaret#13":    ["faq_bddk_ucret#21"],                    # hangi ücretler alınabilir (m.6, Ek-1)
    "faq_bddk_ucret#13": ["faq_banka_ziraat#5"],                   # ekspertiz ücreti (m.10/2)
    "faq_ticaret#5":     ["faq_bddk_ucret#12"],                    # tahsis ücreti (m.10/1)
}
MERGED_AWAY = {m for ms in MERGES.values() for m in ms}

TOPIC = {"faq_bddk_ucret": "banka_ucretleri", "faq_bddk_diger": "banka_genel", "faq_ticaret": "tuketici_kredisi",
         "faq_banka_ziraat": "kredi", "faq_banka_garanti": "kredi_karti", "faq_kvkk": "kisisel_veri"}

# Rough guess whether our 6 documents answer it: evet / kismen / hayir. A GUESS to check while labeling.
NO = {"faq_bddk_diger#1", "faq_bddk_diger#2", "faq_bddk_diger#3", "faq_bddk_diger#4", "faq_bddk_diger#5",
      "faq_bddk_diger#6", "faq_bddk_diger#7", "faq_bddk_diger#8", "faq_bddk_diger#9", "faq_bddk_diger#11",
      "faq_bddk_diger#13", "faq_bddk_diger#14", "faq_bddk_diger#16", "faq_bddk_diger#17", "faq_bddk_diger#18",
      "faq_banka_ziraat#1", "faq_banka_ziraat#2", "faq_banka_ziraat#3", "faq_banka_ziraat#4", "faq_banka_ziraat#6",
      "faq_banka_ziraat#7", "faq_ticaret#18", "faq_ticaret#19", "faq_ticaret#21",
      "faq_kvkk#1", "faq_kvkk#2", "faq_kvkk#25", "faq_kvkk#37", "faq_kvkk#42"}
PARTLY = {"faq_bddk_ucret#20", "faq_bddk_diger#15", "faq_ticaret#3", "faq_ticaret#4", "faq_ticaret#10",
          "faq_ticaret#11", "faq_ticaret#12", "faq_ticaret#20", "faq_banka_garanti#2", "faq_banka_garanti#6",
          "faq_banka_garanti#8", "faq_banka_garanti#9", "faq_banka_garanti#10",
          "faq_kvkk#10", "faq_kvkk#14", "faq_kvkk#17", "faq_kvkk#18", "faq_kvkk#21", "faq_kvkk#22", "faq_kvkk#26",
          "faq_kvkk#28", "faq_kvkk#29", "faq_kvkk#30", "faq_kvkk#31", "faq_kvkk#32", "faq_kvkk#35", "faq_kvkk#48"}
# KVKK questions about the Authority's own organisation: answerable, but not what a bank customer/employee asks.
LOW_FIT = {f"faq_kvkk#{i}" for i in [75, 82, 83, 84, 86, 87, 88, 89, 90, 91, 92, 93, 95, 96, 97, 98, 99]}

rows = []
for src, (url, qs) in SOURCES.items():
    for i, q in enumerate(qs, 1):
        rows.append({"source": src, "source_ref": f"{src}#{i}", "source_url": url, "question": q})
for i, q in KVKK.items():
    rows.append({"source": "faq_kvkk", "source_ref": f"faq_kvkk#{i}", "source_url": KVKK_100, "question": q})
n_raw = len(rows)
rows = [r for r in rows if r["source_ref"] not in MERGED_AWAY]

# --- Automatic keyword hint: top-2 articles by word TF-IDF (crude stemming: first 6 letters).
arts = [json.loads(l) for l in open(ARTICLES, encoding="utf-8")]
arts = [a for a in arts if not a["is_repealed"]]
def stem(text):
    text = text.replace("İ", "i").replace("I", "ı").lower()
    return " ".join(w[:6] for w in re.findall(r"\w+", text))
docs = [stem(f"{a['heading']} {a['heading']} {a['text']}") for a in arts]
vec = TfidfVectorizer(sublinear_tf=True, min_df=1)
A = vec.fit_transform(docs)
Q = vec.transform([stem(r["question"]) for r in rows])
sims = cosine_similarity(Q, A)

out = []
for k, r in enumerate(rows, 1):
    top = sims[k - 1].argsort()[::-1][:2]
    ref = r["source_ref"]
    out.append({
        "qid": f"Q{k:03d}",
        "question": r["question"],
        "source": r["source"],
        "source_ref": ref,
        "source_url": r["source_url"],
        "also_in": ";".join(MERGES.get(ref, [])),
        "topic": TOPIC[r["source"]],
        "in_corpus_guess": "hayir" if ref in NO else "kismen" if ref in PARTLY else "evet",
        "scenario_fit": "dusuk" if ref in LOW_FIT else "yuksek",
        "keyword_hint": " ; ".join(f"{arts[i]['doc_id']} {arts[i]['article']}" for i in top),
    })

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader(); w.writerows(out)

from collections import Counter
print(f"raw {n_raw} -> merged away {len(MERGED_AWAY)} -> {len(out)} candidates")
print("by source:", dict(Counter(o['source'] for o in out)))
print("in corpus:", dict(Counter(o['in_corpus_guess'] for o in out)))
print("scenario fit:", dict(Counter(o['scenario_fit'] for o in out)))
fit = [o for o in out if o["scenario_fit"] == "yuksek"]
print("high-fit by topic x corpus:", dict(Counter((o['topic'], o['in_corpus_guess']) for o in fit)))
print(f"Wrote {OUT}")
