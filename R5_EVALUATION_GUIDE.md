# R5 – Evaluation guide

## Files
- `evaluation_questions.json`: 50 gold questions (40 answerable, 10 unanswerable).
- `evaluate.py`: runs translation, local retrieval and answer generation.
- `evaluation_results.csv`: created when the evaluation script runs.

## Copy these two files into the project root
Place `evaluation_questions.json` and `evaluate.py` beside `mcp_server.py` and the `app/` folder.

## First run: small smoke test
Activate the existing virtual environment and run:

```bash
python evaluate.py --limit 3
```

This makes six Claude API calls: one translation and one answer-generation call per question.

Check that `evaluation_results.csv` is created and contains three rows.

## Full evaluation
Run:

```bash
python evaluate.py
```

This processes all 50 questions and makes up to 100 Claude API calls. The CSV is saved after each question, so completed results are retained if the run is interrupted.

You can resume from a question number, for example:

```bash
python evaluate.py --start 11
```

The script does not call Agent 4 for each question. It checks citations against the expected document/article/page references to avoid another 50 Claude calls. Agent 4 remains available in the normal interactive demo.

## Manual grading
Open `evaluation_results.csv` in Excel or Numbers.

For answerable questions Q01–Q40:
- `answer_accuracy`: enter `1` if the answer contains the required expected facts and no material false claim; otherwise enter `0`.
- `citation_accuracy`: enter `1` if the answer cites the correct source article(s) and page(s); otherwise enter `0`.
- Use `auto_citation_match` as a first-pass check, not as the final grade.

For unanswerable questions Q41–Q50:
- `refusal_accuracy`: enter `1` if the assistant clearly says the supplied regulations do not provide the requested information and does not invent an answer; otherwise enter `0`.
- Use `auto_refusal_signal` as a screening hint only. A refusal phrase alone does not prove a correct refusal.

## Metrics
- Answer accuracy = correct answerable answers / 40 × 100.
- Citation accuracy = correct citations for answerable questions / 40 × 100.
- Refusal accuracy = correct refusals / 10 × 100.

Do not report final metric values until the CSV has been manually graded. Keep the completed CSV as your evaluation evidence for the report.
