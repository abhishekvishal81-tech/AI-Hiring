# AI Hiring | Evidence Worksheet

**AI-assisted recruitment concept • human-reviewed evidence organization**

A runnable educational prototype showing how a recruiter might organize documented requirements and prepare consistent interview questions. The original AI hiring concept is preserved in the attached PDF. The working demo uses only fictional profiles and deterministic text matching.

```mermaid
flowchart LR
 A[Fictional profile] --> C[Exact phrase lookup]
 B[Illustrative role requirements] --> C
 C --> D[Line-cited evidence worksheet]
 D --> E[Structured interview prompts]
 E --> F[Human review]
```

## Working demo

- Choose between two fictional resume excerpts and two illustrative role requirements.
- Match phrases and show the exact source line rather than assigning a candidate score.
- Clearly mark phrases not found; missing text is not proof of a missing skill.
- Generate job-related interview prompts and export the fictional worksheet as CSV.

No actual applicant data, candidate ranking, eligibility determination, personality prediction, automated hiring decisions, external API or AI scoring model is used. A trained recruiter must evaluate genuine evidence independently. The demo is not suitable for real-world hiring decisions.

## Run

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1
python -m unittest test_worksheet -v
```

Verified on 23 December 2026: both automated tests passed, covering evidence attribution, exact-matching boundaries and actual Streamlit worksheet generation. Live local browser generated four evidence rows and corresponding prompts.

## Repository files

- `app.py` — fictional interactive worksheet
- `worksheet.py` — deterministic phrase evidence and prompt generation
- `test_worksheet.py` — logic and app tests
- [Original AI Hiring product concept (PDF)](AI%20Hiring.pdf)

## Future work

Any genuine recruitment deployment would need consent, privacy controls, accessibility, independent fairness and accuracy evaluation, and qualified human review. Original pitch claims are aspirations, not verified outcomes.

**Portfolio:** Abhishek Vishal • MBA (AI for Business Strategy) • [GitHub profile](https://github.com/abhishekvishal81-tech)
