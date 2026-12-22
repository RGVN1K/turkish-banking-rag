"""
Checks and warnings that don't need a language model.

- check()   : are the copied sentences really in the article, do the cited sources exist, does
              every number in the answer appear in the articles?
- notices() : warnings we add to an answer by code. The test showed two problems that the model
              can't solve, because its answer matches the text of the law:
              1. Amounts in the law can be out of date. Law 6502, Article 68 says "otuz bin" lira,
                 and the same article says the limit is raised every year.
              2. Temporary articles ("Geçici Madde") may have applied only for a past period.
"""
import re

ONES = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
TENS = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def plain(text: str) -> str:
    """Ignore differences that don't change the meaning: case, spaces, quote marks, â/a."""
    text = text.replace("İ", "i").replace("I", "ı").lower()
    text = text.translate(str.maketrans("âîû", "aiu"))  # asgarî = asgari
    text = re.sub(r"[’‘´`]", "'", text)
    text = re.sub(r"[“”]", '"', text)
    return re.sub(r"\s+", " ", text).strip(" .\"'")


VALUES = {w: n for n, w in enumerate(ONES) if w} | {w: n * 10 for n, w in enumerate(TENS) if w} | {"yüz": 100, "bin": 1000}
WORD = "|".join(sorted(VALUES, key=len, reverse=True))
SUFFIX = r"(?:[iıuü]nc[iıuü]|nc[iıuü]|s?[iıuü]n?[iıaeuü]?|[dt][ea]n?)?"


def written_numbers(text: str) -> set[int]:
    """Laws often write numbers as words: "on beş gün", "yirmidört saat", "yüzelli lira" -> {15, 24, 150}."""
    found = set()
    for m in re.finditer(rf"\b((?:{WORD})(?:\s?(?:{WORD}))*){SUFFIX}\b", text):
        total = part = 0
        for w in re.findall(WORD, m.group(1)):
            v = VALUES[w]
            if v == 1000:
                total, part = total + (part or 1) * 1000, 0
            elif v == 100:
                part = (part or 1) * 100
            else:
                part += v
        found.add(total + part)
    return found


def number_found(number: str, text: str) -> bool:
    if re.search(rf"(?<![\d.,]){re.escape(number)}(?!\d|[.,]\d)", text):
        return True
    digits = number.replace(".", "")
    return digits.isdigit() and (int(digits) in written_numbers(text)
                                 or re.search(rf"(?<!\d){digits}(?!\d)", re.sub(r"(?<=\d)\.(?=\d{3})", "", text)) is not None)


def check(context: dict, a: dict) -> dict:
    passages = {p["n"]: p for p in context["passages"]}
    quotes = [(int(q["kaynak"].lstrip("K")), q["alinti"]) for q in a["kanitlar"]]
    bad_quotes = []
    for n, quote in quotes:
        # A model may join two sentences with "..." or take only item c) of a list: check each part.
        pieces = [plain(x) for x in re.split(r"\.\.\.|…|(?:^|\s)(?=[a-zçğış]\))", quote) if plain(x)]
        source = plain(passages[n]["title"] + " " + passages[n]["text"]) if n in passages else ""
        if not pieces or not all(x in source for x in pieces):
            bad_quotes.append(quote)
    cited = {int(x) for group in re.findall(r"\[([K\d,\s]+)\]", a["cevap"]) for x in re.findall(r"\d+", group)}
    text = plain(" ".join(p["title"] + " " + p["text"] for p in passages.values()) + " " + context["question"])
    body = re.sub(r"\[[K\d,\s]+\]", "", a["cevap"])
    numbers = {x.rstrip(".,") for x in re.findall(r"\d[\d.,/]*", body)}
    used = {passages[n]["article"] for n in cited if n in passages}
    return {"n_quotes": len(quotes), "bad_quotes": bad_quotes, "cited": sorted(cited),
            "bad_sources": sorted(cited - set(passages)),
            "right_source": any(context.get("labels", {}).get(x) == "2" for x in used),
            "unknown_numbers": sorted(x for x in numbers if not number_found(x, text))}


MONEY = re.compile(r"\bTL\b|₺|\blira", re.IGNORECASE)


def notices(answer: dict, passages: list[dict]) -> list[str]:
    """Warnings in Turkish, shown under the answer."""
    if answer["durum"] == "yok":
        return []
    out = []
    quotes = " ".join(q["alinti"] for q in answer["kanitlar"])
    if MONEY.search(answer["cevap"] + " " + quotes):
        out.append("Kanun metnindeki tutarlar güncel olmayabilir. Bu tür sınırlar çoğunlukla her yıl artırılır; "
                   "güncel tutarı ilgili kurumun sitesinden kontrol edin.")
    used = set(check({"passages": passages, "question": ""}, answer)["cited"])
    used |= {int(q["kaynak"].lstrip("K")) for q in answer["kanitlar"]}
    if any(p["n"] in used and "Geçici Madde" in p["title"] for p in passages):
        out.append("Bu cevap geçici bir maddeye dayanıyor. Geçici maddeler yalnızca belirli bir dönem veya belirli "
                   "kişiler için geçerli olabilir; bugün sizin için geçerli olduğunu varsaymayın.")
    return out
