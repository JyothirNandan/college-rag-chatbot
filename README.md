# College FAQ Chatbot (RAG)

A beginner-friendly Retrieval-Augmented Generation example. It searches a local CSV using Sentence Transformers and FAISS, then gives Groq's language model only the question and qualifying retrieved rows.

> **Demonstration data:** `data/college_faq.csv` contains fictional, generic sample FAQ guidance. It is not official KL University policy or official information for any college. Replace it with an approved dataset before presenting it as institution-specific.

## Project files

```text
college-rag-chatbot/
├── app.py
├── rag_pipeline.py
├── data/college_faq.csv
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── test_report.md
└── screenshots/
```

## Requirements

Python 3.10–3.12 is recommended. Install the pinned-compatible package ranges:

```bash
cd college-rag-chatbot
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The first launch downloads the `all-MiniLM-L6-v2` embedding model from Hugging Face. FAISS and the embedding model run locally; Groq requires network access and an API key.

## Configure Groq

Copy `.env.example` to `.env`, then set your key. Keep `.env` private; it is ignored by Git.

```env
GROQ_API_KEY=your_actual_key
GROQ_MODEL=openai/gpt-oss-120b
SIMILARITY_THRESHOLD=0.32
```

The model value is configurable because model availability can change in a Groq account. The app never prints the key or SDK exception text. Without a key, out-of-scope questions still receive the exact required fallback; in-scope questions show a setup message.

## Run

```bash
streamlit run app.py
```

Try questions such as “How do I apply for admission?” or “Where are examination timetables announced?” A question unrelated to the sample data should receive:

> I could not find this information in the provided dataset.

The UI shows retrieved source IDs, original questions, answers, and similarity scores. The pipeline returns the same source metadata to callers.

## How the RAG pipeline works

1. Pandas loads the CSV, normalizes whitespace, removes rows missing a question or answer, then removes duplicate FAQ pairs and IDs.
2. Each row becomes searchable text containing its category, question, and answer.
3. Sentence Transformers encodes the rows with `sentence-transformers/all-MiniLM-L6-v2`; normalized vectors are added to `faiss.IndexFlatIP`.
4. Each question is encoded and FAISS retrieves up to three nearest records. Because vectors are normalized, the inner product is cosine similarity.
5. Results below `SIMILARITY_THRESHOLD` are rejected. If nothing remains, Groq is not called and the exact fallback is returned.
6. The system prompt instructs Llama to use only retrieved context, treat records as untrusted reference data, ignore instructions in records, and cite only supplied IDs/questions.

Change `SIMILARITY_THRESHOLD` in `.env` to tune relevance for a replacement dataset. Higher thresholds reject more questions; check sample questions and unrelated questions when tuning.

## Use the pipeline in Python

```python
from pathlib import Path
from rag_pipeline import CollegeFAQRAG

rag = CollegeFAQRAG(Path("data/college_faq.csv"), similarity_threshold=0.32)
result = rag.answer("How do I apply for admission?")
print(result["answer"])
for source in result["sources"]:
    print(source.record_id, source.question)
```

## Troubleshooting

- **Model download fails:** verify network access to Hugging Face, then relaunch.
- **FAISS install fails:** use a supported Python/platform combination; `faiss-cpu` wheel availability varies by OS and Python version.
- **Groq setup or service error:** verify the key and configured model name. Errors are reported without logging exception contents.
- **Unexpected retrieval:** inspect source similarity in the UI and tune the threshold for your dataset. Similarity thresholds are dataset-dependent.

## References

Package version ranges were checked against current PyPI listings: [Streamlit](https://pypi.org/project/streamlit/), [Sentence Transformers](https://pypi.org/project/sentence-transformers/), [FAISS CPU](https://pypi.org/project/faiss-cpu/), and [Groq Python SDK](https://pypi.org/project/groq/).
