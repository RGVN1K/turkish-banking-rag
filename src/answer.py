"""
Stage 6: write an answer from the retrieved articles only.

What keeps the model honest:
1. The prompt allows only the given articles as a source and gives it a way out ("yok").
2. The model must first copy the sentences it relies on, word for word, then write the answer.
   Copied sentences can be checked by code: either they are in the article or they aren't.
3. Every claim carries the number of its source, like [K2].
None of this guarantees a correct answer, which is why eval/check_answers.py measures it.

Changed after reading the first answers of the small model (prompt version 1, dev questions):
- Sources are called K1, K2... instead of 1, 2...: the model mixed up "source 3" with "Madde 13".
  The schema now also allows only the labels that exist.
- At most 4 quotes: in two answers the model copied the same sentence until it ran out of space.
- The answer comes before the status. The model said "yok" first and then explained the rule
  that answers the question.
- Rules 3, 4 and 8 below.
"""
from llm import PATIENT, generate

SYSTEM = """Sen Türk bankacılık mevzuatı hakkında bilgi veren bir asistansın. Kullanıcı bir banka müşterisidir, hukukçu değildir.

Sana K1, K2 gibi etiketlerle numaralanmış kaynaklar verilir. Bu etiketler madde numarası değildir.

Kurallar:
1. YALNIZCA verilen kaynakları kullan. Kendi bilgini, tahminini veya başka kanunları ekleme.
2. "kanitlar": Cevabı dayandırdığın en önemli 1-4 cümleyi kaynaktan KELİMESİ KELİMESİNE kopyala. Aynı cümleyi tekrar yazma.
3. Müşteri günlük dille sorar, kanun hukuk diliyle yazar. Kelimeler farklı olsa da aynı şeyden söz ediyorlarsa kaynağı kullan.
4. "cevap": Sade Türkçe ile en fazla 120 kelime. İlk cümlede sorunun cevabını ver, sonra koşulları ve istisnaları ekle. Kural bir koşula bağlıysa koşulu söyle.
5. Her bilginin sonuna kaynağının etiketini köşeli parantezle yaz, örneğin [K2].
6. Süre, tutar ve oranları kaynakta yazdığı gibi aktar. Hesaplama yapma, kaynakta olmayan sayı yazma.
7. "durum" alanını cevabını yazdıktan sonra seç:
   - "tam": kaynaklar soruyu cevaplıyor. Cevap bir koşula bağlı olsa da "tam" seç.
   - "kismi": kaynaklar sorulanın yalnızca bir kısmını cevaplıyor. Cevapta neyin eksik olduğunu söyle.
   - "yok": kaynaklarda sorunun cevabı yok, yalnızca konu benziyor. Cevapta bunu tek cümleyle söyle ve "kanitlar" listesini boş bırak.
8. "Geçici Madde" başlıklı kaynaklar geçmişteki belirli bir dönem için olabilir. Bunları bugün geçerli genel kural gibi anlatma."""


def build_schema(passages: list[dict]) -> dict:
    """The JSON form the model must fill in. The fields are written in this order."""
    return {
        "type": "object",
        "properties": {
            "kanitlar": {
                "type": "array",
                "maxItems": 4,
                "items": {
                    "type": "object",
                    "properties": {
                        "kaynak": {"type": "string", "enum": [f"K{p['n']}" for p in passages]},
                        "alinti": {"type": "string"},
                    },
                    "required": ["kaynak", "alinti"],
                },
            },
            "cevap": {"type": "string"},
            "durum": {"type": "string", "enum": ["tam", "kismi", "yok"]},
        },
        "required": ["kanitlar", "cevap", "durum"],
    }


def build_user_prompt(question: str, passages: list[dict]) -> str:
    sources = "\n\n".join(f"[K{p['n']}] {p['title']}\n{p['text']}" for p in passages)
    return f"KAYNAKLAR:\n\n{sources}\n\nSORU: {question}"


def answer(model: str, question: str, passages: list[dict], waits: tuple = PATIENT) -> tuple[dict | None, dict]:
    return generate(model, SYSTEM, build_user_prompt(question, passages), build_schema(passages), waits)
