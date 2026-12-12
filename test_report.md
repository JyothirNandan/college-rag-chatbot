# Test Report

## Status

Implementation and runtime testing completed successfully.
The application was launched using Streamlit and verified with
the Groq API.

## Test Results

| No. | Question | Expected Answer | Actual Result | Grounded |
|---|---|---|---|---|
| 1 | Tell me about admissions | Explain the admission process using the FAQ dataset. | Generated an admission-related answer with FAQ sources. | Yes |
| 2 | What is the capital of Japan? | I could not find this information in the provided dataset. | Returned the exact fallback response. | Yes |
| 3 | What is the admission process at this college? | Explain the admission process using relevant FAQ records. | Retrieved admission FAQs and generated a relevant answer. | Yes |
| 4 | What facilities are available for students? | Describe facilities using available FAQ records. | Retrieved hostel, accessibility, and transportation information. | Yes |
| 5 | What placement support does the college provide? | Describe placement support without guaranteeing outcomes. | Generated a placement-related answer using placement FAQs. | Yes |
| 6 | Where are examination timetables announced? | Through the student portal and department notices. | Correctly stated that timetables are announced through the student portal and department notices. | Yes |
| 7 | What documents are required for admission? | Academic transcripts, proof of identity, recent photograph, and program-specific certificates. | Returned the same document requirements using FAQ-002. | Yes |
| 8 | Does the college guarantee placements for every student? | No. Placement participation does not guarantee an offer. | Correctly explained that selection depends on employer criteria and student performance. | Yes |
| 9 | What transportation facilities are available for students? | Transport routes may be available; coverage and seats depend on the current schedule. | Correctly described transport availability and where to check routes. | Yes |
| 10 | How can students check their examination results? | Results are published in the student portal after official release. | Correctly stated that results can be viewed in the student portal after official release. | Yes |

## Additional Verification

1. Confirmed that 62 cleaned FAQ records load successfully.
2. Verified retrieval of relevant FAQ source IDs.
3. Tested differently worded questions.
4. Verified the exact fallback response for an unrelated question.
5. Confirmed that retrieved similarity scores and source records are displayed.

## Security and Grounding Notes

- The API key is stored in `.env` and excluded by `.gitignore`.
- The dataset is embedded locally.
- Only the question and qualifying retrieved records are sent to Groq.
- The generation prompt instructs the LLM to answer only from retrieved context.
- Low-relevance questions use the exact fallback response without requesting a Groq answer.
- The dataset contains demonstration information and is not official university policy.

## Conclusion

All 10 question-answer tests passed during manual runtime testing.
The chatbot demonstrated relevant retrieval, grounded responses,
source display, and correct fallback behavior.