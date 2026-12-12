# Test Report

## Status


Implementation and runtime testing completed successfully.

The application was launched using Streamlit and verified with the Groq API.

### Tests successfully performed

1. Confirmed that 62 cleaned FAQ records load successfully.
2. Tested admission questions and verified grounded answers with FAQ source IDs.
3. Tested a differently worded admission question and verified relevant retrieval.
4. Tested student facilities and retrieved hostel, transportation, and accessibility information.
5. Tested placement support and verified placement-related sources.
6. Tested an unrelated question and confirmed the exact dataset fallback response.

All the above tests passed.

## Manual acceptance checklist

Run these checks after installation and `.env` setup:

1. Launch with `streamlit run app.py`; confirm the sidebar reports 62 cleaned records.
2. Ask “How do I apply for admission?”; verify the response is grounded in the FAQ and cites returned `FAQ-` IDs and original questions.
3. Ask “Where are examination timetables announced?”; verify the source is from the Examination category.
4. Ask an unrelated question such as “What is the capital of Japan?”; verify the response is exactly `I could not find this information in the provided dataset.` and no Groq answer is requested when all similarity scores are below threshold.
5. Temporarily unset `GROQ_API_KEY`; confirm the UI shows a setup message for a retrieved query and does not reveal a key.
6. Create a copy of the CSV with a duplicate FAQ pair and an empty answer; initialize `CollegeFAQRAG` against it and confirm the duplicate and unusable row are removed.
7. Add instruction-like text to a dataset answer in a disposable CSV; verify it is passed only as retrieved reference data and the system prompt says to ignore dataset instructions.

## Security and grounding notes

- The CSV is embedded locally; only the user's question and up to three threshold-qualified records are sent to Groq.
- The API key is loaded from `.env` by `python-dotenv`, excluded by `.gitignore`, and not rendered in the UI.
- Low-relevance questions bypass Groq and use the exact fallback. For relevant-looking queries, the prompt directs the LLM to fall back when context is insufficient; generative systems cannot provide a mathematical guarantee against every model error, so validate answers when deploying with real institutional data.
