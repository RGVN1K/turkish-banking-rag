"""
One-off helper: add the file_name column to sources.csv and correct the format column.

Run once from the project folder:  python fix_sources.py
You can delete this file afterwards.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "sources.csv"
RAW_DIR = ROOT / "data" / "raw"

# doc_id -> (file name in data/raw, real format we found by inspecting the file)
KNOWN_FILES = {
    "kart_kanunu": ("1.5.5464.docx", "docx"),
    "kart_yonetmelik": ("7.5.11180.doc", "html"),  # .doc extension, but HTML inside
    "bankacilik_kanunu": ("1.5.5411.doc", "doc"),
    "kvkk": ("1.5.6698.doc", "doc"),
    "tuketici_kanunu": ("1.5.6502.doc", "doc"),
}

# dtype=str keeps "5464" and "2020/7" as text; keep_default_na=False keeps empty
# cells empty instead of turning them into NaN.
df = pd.read_csv(CSV_PATH, dtype=str, keep_default_na=False, encoding="utf-8-sig")

if "file_name" not in df.columns:
    df["file_name"] = ""

for doc_id, (file_name, fmt) in KNOWN_FILES.items():
    mask = df["doc_id"] == doc_id
    if not mask.any():
        print(f"WARNING: {doc_id} is not in sources.csv")
        continue
    df.loc[mask, "file_name"] = file_name
    df.loc[mask, "format"] = fmt

# The tebliğ was saved from the browser as HTML; pick up whichever .htm/.html file is in data/raw.
html_files = sorted(p.name for p in RAW_DIR.glob("*.htm*"))
teblig_mask = df["doc_id"] == "ucret_teblig"
if teblig_mask.any():
    if len(html_files) == 1:
        df.loc[teblig_mask, "file_name"] = html_files[0]
        df.loc[teblig_mask, "format"] = "html"
    else:
        print(f"WARNING: expected exactly one .html file in data/raw for ucret_teblig, found: {html_files}")

df.to_csv(CSV_PATH, index=False, encoding="utf-8")

# Show the result and flag files that don't exist yet
print(df[["doc_id", "format", "file_name"]].to_string(index=False))
missing = [n for n in df["file_name"] if n and not (RAW_DIR / n).exists()]
if missing:
    print(f"\nNot found in data/raw: {missing}")
