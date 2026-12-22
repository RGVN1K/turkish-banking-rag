# Turkish Banking RAG

Ask a question about Turkish retail-banking law in everyday Turkish and get an answer that shows the exact articles behind it. Cards, consumer credit, fees, deposits and personal data are covered.

![Demo page: the answer on the left, the articles it relies on on the right](docs/demo.png)

The point of the project is the measuring, not the chatbot. Every design choice was tried on 32 development questions, the system was frozen in git, and then it was run on 46 test questions it had never been tuned on.

## Results on the test questions

**Search: 36 test questions that the documents fully answer**

| Method | hit@5 | nDCG@10 |
|---|---|---|
| Fixed 400-token windows + bge-m3 | 0.750 | 0.566 |
| BM25 (first 5 letters of each word) | 0.639 | 0.594 |
| Hybrid: BM25 + bge-m3, rank fusion | 0.833 | 0.689 |
| One chunk per article + bge-m3 | 0.833 | 0.726 |
| **Final: 20 candidates from bge-m3 and BM25, then a reranker** | **0.861** | **0.764** |

hit@5 is the share of questions with an answering article in the first five results.

**Answers: all 46 test questions, same articles and same prompt for both models**

| | Gemini 3.5 Flash-Lite (API) | Qwen3.5 4B (local) |
|---|---|---|
| Answered when the article was there | 30/31 | 31/31 |
| Admitted that the documents have no answer | 3/5 | 2/5 |
| Quotes found word for word in the cited article | 54/56 | 63/72 |
| Cited an article labeled as the answer | 29/30 | 19/31 |
| **Clearly wrong when read against the law** | **3/46** | **at least 13/46** |

## What I learned

1. **Splitting by article beats fixed windows.** The nDCG difference is +0.16 on the test set, with a 95% interval of 0.09 to 0.23. Part of it comes from the metric, because a fixed window can cover several articles. With an equal amount of text (2,000 tokens) the gap is small and uncertain.
2. **A promising result did not repeat.** On the development set the reranker raised hits on everyday-language questions from 4/8 to 7/8. On the test set it stayed at 7/10. Its nDCG gain there is +0.04, with an interval from -0.01 to 0.09. Without a separate test set I would have reported a gain that isn't proven.
3. **Hybrid search added nothing measurable here**, although it is often recommended.
4. **A true quote is not a correct answer.** All three wrong Gemini answers passed the automatic quote and number checks. The quotes were real, but the rule didn't fit the question.
5. **Faithful to the source is not the same as up to date.** Law 6502 says disputes below "otuz bin" lira go to the consumer arbitration committee. The same article raises that limit every year, so the number in the text is old. The demo adds a warning by code whenever an answer contains an amount.
6. **The 4B local model was not good enough.** It told a customer that a bank employee may share their balance, which is the opposite of the law. A bank that can't send data outside would need a larger local model.

## How it works

```
question
  -> bge-m3 vectors + BM25           20 candidate chunks
  -> bge-reranker-v2-m3              best 5 articles
  -> Gemini 3.5 Flash-Lite           quotes first, then the answer, then "full / partial / none"
  -> checks in plain Python          are the quotes and numbers really in the articles?
  -> warnings in plain Python        amounts that may be old, temporary articles
```

Vectors are searched with a plain NumPy dot product. For about 600 chunks this is exact and fast, so a vector database would only add a dependency.

| Choice | Reason |
|---|---|
| bge-m3 | Best score on Turkish legal retrieval in the Mecellem paper (2026) |
| First 5 letters as a Turkish stem | [Can et al. 2008](https://core.ac.uk/download/52933598.pdf) |
| Rank fusion with k = 60 | [Cormack et al. 2009](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf) |
| bge-reranker-v2-m3 | Strong Turkish results in the [LAMAR paper](https://arxiv.org/pdf/2607.22042), Table 12 |

## The questions

78 questions: 54 from public FAQ pages (BDDK, KVKK, the Ministry of Trade, two banks), 10 written by me and 14 drafted with an AI assistant in everyday language. Each is labeled with the articles that answer it (2) or are related (1). To find missing labels, the top results of several search methods were pooled and the plausible ones read.

Everyday questions are much harder than FAQ questions. FAQ pages use the words of the law, customers don't.

## Known limits

- **The question set is small.** Most intervals are wide, so small differences between methods mean nothing. Only 8 questions have no answer in the documents.
- **Labels and answers were not checked by a lawyer.** They were prepared with an AI assistant that read the articles. I reviewed the labels of my own ten questions.
- **Dangerous failure:** for "there is a charge I don't recognize, how long can I object?" the search misses the right article and the model answers "two years". Law 5464, Article 11 gives 10 days after the payment due date.
- **The texts are a snapshot** from 2 December 2026 and contain only six documents.
- **Questions go to Google.** On the free tier Google may use them to improve its products.

This is a portfolio project, not legal advice.

## Run it

You need Python 3.11, about 5 GB of disk space for the models and a free Gemini API key. A GPU with 6 GB is enough; a CPU also works but is slower.

```bash
# PyTorch first, with CUDA (on Windows a plain "pip install torch" is CPU-only)
pip install torch --index-url https://download.pytorch.org/whl/cu128
pip install -r requirements.txt

# Copy .env.example to .env and put your key in it, then:
python src/embed_chunks.py --all
streamlit run app.py
```

To repeat the evaluation:

```bash
python eval/compare_retrieval.py                   # BM25, vectors, hybrid
python eval/compare_reranker.py
python eval/build_contexts.py
python eval/run_answers.py --model gemini-lite     # or qwen, with Ollama running
python eval/check_answers.py
```

These use the development questions. Add `--split test` for the test questions.

## Project structure

```
app.py            demo page (Streamlit)
src/              cleaning, chunking, search, answering, checks
eval/             question set, labels, evaluation scripts
eval/results/     every score and every answer, for each question
data/raw/         original documents
data/processed/   cleaned articles and chunks, generated by code
sources.csv       source and download date of each document
```

The two files to read first are `eval/results/test_answers.md` (all answers with their quotes) and `src/verify.py` (the checks).

## Corpus

Six officially published texts: laws 5411, 5464, 6502 and 6698, the regulation on bank and credit cards, and communiqué 2020/7 on fees. Together they have 448 articles in force. Under Article 31 of the Turkish Law on Intellectual and Artistic Works (No. 5846), officially published legislation may be freely reproduced and processed.
