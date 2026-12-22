"""
Stage 7: demo page. Ask a question in Turkish, get an answer with the articles behind it.

Run from the project folder:  streamlit run app.py

It uses exactly the search, prompt and model we measured on the test questions. Only the
warnings under the answer are added here (src/verify.py); they never change the answer.
"""
import re
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from answer import answer
from llm import LLMS, QUICK, LLMError
from verify import check, notices

MODEL = "gemini-lite"
CORPUS_DATE = "2 Aralık 2026"
EXAMPLES = {
    "Kartı kapattırma süresi": "Kredi kartımı kapattırmak istiyorum, banka bunu kaç gün içinde yapmak zorunda?",
    "Geciken kredi taksiti": "Kredi taksitimi bir ay geciktirdim, banka hemen bütün borcu isteyebilir mi?",
    "Mahkeme dışında başvuru": "Bankayla anlaşamadım, mahkemeye gitmeden nereye başvurabilirim?",
}
STATUS = {
    "tam": ("Kaynaklar soruyu cevaplıyor", "green"),
    "kismi": ("Kaynaklar sorunun bir kısmını cevaplıyor", "orange"),
    "yok": ("Kaynaklarda cevap bulunamadı", "gray"),
}


@st.cache_resource(show_spinner="Arama modelleri yükleniyor (ilk açılışta biraz sürer)...")
def load_retriever():
    from retriever import Retriever
    return Retriever()


@st.cache_data(show_spinner=False)
def search(question: str) -> list[dict]:
    return load_retriever().search(question)


@st.cache_data(show_spinner=False)
def ask(question: str, passages: list[dict]) -> dict | None:
    """Cached: asking the same question again costs no request. Errors are not cached."""
    return answer(MODEL, question, passages, QUICK)[0]


def safe(text: str) -> str:
    """Show the text of the law as it is: *, _, $, # and ~ must not turn into formatting."""
    return re.sub(r"([\\`*_{}\[\]$#~<>|])", r"\\\1", text).replace("\n", "  \n")


def show_answer(question: str, passages: list[dict], a: dict) -> None:
    label, color = STATUS[a["durum"]]
    st.badge(label, color=color)
    st.markdown(re.sub(r"\\\[(K[\dK, ]+)\\\]", r"**[\1]**", safe(a["cevap"])))
    for text in notices(a, passages):
        st.warning(text, icon="⚠️")
    result = check({"passages": passages, "question": question}, a)
    problems = len(result["bad_quotes"]) + len(result["bad_sources"]) + len(result["unknown_numbers"])
    if problems:
        st.warning("Otomatik kontrol bu cevapta kaynakla uyuşmayan bir alıntı, sayı veya kaynak numarası buldu. "
                   "Aşağıdaki madde metnini okuyun.", icon="⚠️")
    elif a["kanitlar"]:
        st.caption("Otomatik kontrol: alıntılar ve sayılar madde metinlerinde bulundu. "
                   "Bu, yorumun doğru olduğunu garanti etmez.")


def show_sources(passages: list[dict], a: dict | None, bad_quotes: list[str]) -> None:
    quotes = {}
    for q in (a or {}).get("kanitlar", []):
        quotes.setdefault(q["kaynak"], []).append(q["alinti"])
    # Articles used in the answer come first; the others stay visible so the user sees what was searched.
    for p in sorted(passages, key=lambda p: f"K{p['n']}" not in quotes):
        key = f"K{p['n']}"
        with st.expander(f"**{key}** · {safe(p['title'])}", expanded=key in quotes):
            for quote in quotes.get(key, []):
                mark = "⚠️ Metinde birebir bulunamadı" if quote in bad_quotes else "Dayanak cümle"
                st.markdown(f"**{mark}**")
                st.markdown("> " + safe(quote).replace("\n", "\n> "))
            st.markdown("**Madde metni**")
            st.markdown(safe(p["text"]))


def main() -> None:
    st.set_page_config(page_title="Bankacılık mevzuatı asistanı", page_icon="⚖️", layout="wide")
    st.title("Bankacılık mevzuatı asistanı")
    st.write("Kart, kredi, ücret, mevduat ve kişisel veri konularında sorunuzu yazın. "
             "Cevap yalnızca altı mevzuat metnine dayanır ve kullandığı maddeyi gösterir.")

    # A click on an example fills the question box. This must happen before the box is drawn.
    columns = st.columns(len(EXAMPLES))
    for column, (label, example) in zip(columns, EXAMPLES.items()):
        if column.button(label, width="stretch"):
            st.session_state["question"] = example
            st.session_state["asked"] = example

    with st.form("ask", border=False):
        typed = st.text_input("Sorunuz", key="question", max_chars=500,
                              placeholder="Örneğin: Kartım çalındı, harcamalardan ben mi sorumluyum?")
        if st.form_submit_button("Sor", type="primary"):
            st.session_state["asked"] = typed.strip()

    question = st.session_state.get("asked")
    if question:
        with st.spinner("Maddeler aranıyor..."):
            passages = search(question)
        a, error = None, None
        with st.spinner("Cevap yazılıyor..."):
            try:
                a = ask(question, passages)
            except LLMError as e:
                error = str(e)
        left, right = st.columns([5, 6], gap="large")
        with left:
            st.subheader("Cevap")
            if a:
                show_answer(question, passages, a)
            else:
                st.error("Dil modeline şu an ulaşılamıyor. Bulunan maddeleri yanda okuyabilir, "
                         "birazdan tekrar deneyebilirsiniz.")
                if error:
                    st.caption(error[:200])
        with right:
            st.subheader("Kaynaklar")
            bad = check({"passages": passages, "question": question}, a)["bad_quotes"] if a else []
            show_sources(passages, a, bad)

    st.divider()
    st.caption(f"Bilgi amaçlıdır, hukuki danışmanlık değildir. Metinler {CORPUS_DATE} tarihinde indirildi, sonraki "
               f"değişiklikleri içermez. Sorunuz cevap için Google Gemini'ye ({LLMS[MODEL]['name']}) gönderilir; "
               "ad, kart numarası gibi kişisel bilgi yazmayın.")


if __name__ == "__main__":
    main()
