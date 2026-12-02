"""
Step 1a: convert every raw document to plain UTF-8 text.

Why this step exists:
- The raw files come in mixed formats: real old Word (.doc), modern Word (.docx),
  and HTML (one of them is even HTML saved with a .doc extension).
- python-docx can only read .docx, so instead of writing a separate reader for each
  format we let LibreOffice convert all of them the same way. One converter = one
  set of quirks to understand.

Input : data/raw/<file_name>   (file names listed in sources.csv)
Output: data/interim/<doc_id>.txt  (UTF-8, still uncleaned)

Raw files are never modified. If cleaning goes wrong later, we can always
re-run from here.
"""

import csv
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
INTERIM_DIR = PROJECT_ROOT / "data" / "interim"
SOURCES_CSV = PROJECT_ROOT / "sources.csv"

# Typical install locations on Windows; on Linux/macOS `soffice` is usually on PATH.
SOFFICE_CANDIDATES = [
    r"C:\Program Files\LibreOffice\program\soffice.exe",
    r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
]


def find_soffice() -> str:
    """Locate the LibreOffice command-line executable."""
    on_path = shutil.which("soffice") or shutil.which("libreoffice")
    if on_path:
        return on_path
    for candidate in SOFFICE_CANDIDATES:
        if Path(candidate).exists():
            return candidate
    sys.exit(
        "LibreOffice (soffice) not found. Install it from https://www.libreoffice.org "
        "or add its 'program' folder to PATH."
    )


def load_sources() -> list[dict]:
    """Read sources.csv and check that every row points to an existing raw file."""
    with open(SOURCES_CSV, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    problems = []
    for row in rows:
        name = (row.get("file_name") or "").strip()
        if not name:
            problems.append(f"{row['doc_id']}: file_name is empty")
        elif not (RAW_DIR / name).exists():
            problems.append(f"{row['doc_id']}: {name} not found in data/raw")
    if problems:
        sys.exit("Fix sources.csv first:\n  " + "\n  ".join(problems))
    return rows


def convert_one(soffice: str, src: Path, out_txt: Path) -> None:
    """Convert a single file to UTF-8 text with LibreOffice in headless mode."""
    # LibreOffice names its output after the input file, so we convert into a
    # temporary folder and then move the result to <doc_id>.txt.
    with tempfile.TemporaryDirectory() as tmp:
        cmd = [
            soffice,
            "--headless",
            "--convert-to",
            "txt:Text (encoded):UTF8",  # without ':UTF8' Turkish letters get mangled
            "--outdir",
            tmp,
            str(src),
        ]
        subprocess.run(cmd, check=True, capture_output=True, timeout=300)

        produced = Path(tmp) / (src.stem + ".txt")
        if not produced.exists():
            # Most common cause: a LibreOffice window is already open.
            raise RuntimeError(
                f"LibreOffice produced no output for {src.name}. "
                "Close any open LibreOffice windows and try again."
            )
        text = produced.read_text(encoding="utf-8-sig")  # -sig drops the BOM marker
        out_txt.write_text(text, encoding="utf-8")


def main() -> None:
    soffice = find_soffice()
    rows = load_sources()
    INTERIM_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Using LibreOffice: {soffice}\n")
    for row in rows:
        src = RAW_DIR / row["file_name"].strip()
        out_txt = INTERIM_DIR / f"{row['doc_id']}.txt"
        convert_one(soffice, src, out_txt)

        text = out_txt.read_text(encoding="utf-8")
        print(f"{row['doc_id']:<20} {len(text.split()):>7} words  <- {src.name}")

    print(f"\nDone. Text files are in {INTERIM_DIR}")


if __name__ == "__main__":
    main()