"""Run the 50-question regulation evaluation set.

This script uses the existing translation, retrieval, and answer-generation stages.
It does not call the citation-verification agent: citation accuracy is checked
against the gold article references in evaluation_questions.json.
"""

import argparse
import csv
import json
import re
from pathlib import Path

from app.retrieval import search_regulations
from app.claude_client import translate_question, generate_regulation_answer

PROJECT_DIR = Path(__file__).resolve().parent
QUESTIONS_PATH = PROJECT_DIR / "evaluation_questions.json"
RESULTS_PATH = PROJECT_DIR / "evaluation_results.csv"

REFUSAL_PATTERNS = [
    r"not specified", r"not provided", r"not stated", r"not included",
    r"insufficient information", r"cannot determine", r"cannot confirm",
    r"cannot answer", r"do not contain", r"does not contain",
    r"not available", r"not mentioned", r"the documents? (?:do|does) not",
    r"the regulation does not"
]


def source_is_cited(answer, source):
    """Check whether the expected document and article appear in the answer."""
    answer_lower = answer.lower()
    doc_ok = source["document"].lower() in answer_lower

    # Accept either Turkish "Madde 5" or English "Article 5" citation wording.
    article_number = source["article"].replace("Madde ", "")
    article_patterns = [
        rf"\bmadde\s*{re.escape(article_number)}\b",
        rf"\barticle\s*{re.escape(article_number)}\b",
    ]
    article_ok = any(re.search(p, answer_lower) for p in article_patterns)

    # Page references may be written as "page 2", "p. 2", or a source line.
    page_text = str(source["pages"]).replace("–", "-")
    page_numbers = re.findall(r"\d+", page_text)
    page_ok = any(
        re.search(rf"(?:pages?|p\.?)\s*{re.escape(n)}\b", answer_lower)
        for n in page_numbers
    )
    return doc_ok and article_ok and page_ok


def refusal_signal(answer):
    """Detect explicit refusal language; this is a screening signal, not final grading."""
    text = answer.lower()
    return any(re.search(pattern, text) for pattern in REFUSAL_PATTERNS)


def save_results(rows):
    """Update evaluation rows without deleting existing results or grades."""

    fieldnames = [
        "id", "question", "answerable", "turkish_query",
        "expected_answer_points", "expected_sources", "retrieved_sources",
        "generated_answer", "auto_citation_match", "auto_refusal_signal",
        "answer_accuracy", "citation_accuracy", "refusal_accuracy",
        "reviewer_notes"
    ]

    existing = {}

    if RESULTS_PATH.exists():
        with open(RESULTS_PATH, "r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for old_row in reader:
                if old_row.get("id"):
                    existing[old_row["id"]] = old_row

    for new_row in rows:
        question_id = new_row["id"]
        old_row = existing.get(question_id, {})

        # Preserve human grades and notes when updating an answer.
        for field in [
            "answer_accuracy",
            "citation_accuracy",
            "refusal_accuracy",
            "reviewer_notes"
        ]:
            if not str(new_row.get(field, "")).strip():
                new_row[field] = old_row.get(field, "")

        existing[question_id] = new_row

    ordered_rows = sorted(
        existing.values(),
        key=lambda row: int(row["id"][1:])
    )

    with open(RESULTS_PATH, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(ordered_rows)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--limit", type=int, default=None,
        help="Run only the first N questions (useful for a small test)."
    )
    parser.add_argument(
        "--start", type=int, default=1,
        help="Question number to start from, e.g. --start 6."
    )
    args = parser.parse_args()

    with open(QUESTIONS_PATH, "r", encoding="utf-8") as f:
        questions = json.load(f)

    selected = [q for q in questions if int(q["id"][1:]) >= args.start]
    if args.limit:
        selected = selected[:args.limit]

    rows = []
    print(f"Running {len(selected)} evaluation questions.")
    print("Each question uses two Claude calls: translation and answer generation.")
    print("Results are saved after every question.")

    for index, item in enumerate(selected, start=1):
        print(f"\n[{index}/{len(selected)}] {item['id']}: {item['question']}")

        try:
            turkish_query = translate_question(item["question"])
            retrieved = search_regulations(turkish_query, top_k=5)
            answer = generate_regulation_answer(item["question"], retrieved)

            retrieved_sources = [
                {
                    "document": r["document_name"],
                    "article": r["article_label"],
                    "pages": f"{r['start_page']}-{r['end_page']}",
                    "score": r["score"]
                }
                for r in retrieved
            ]

            if item["answerable"]:
                citation_checks = [
                    source_is_cited(answer, s)
                    for s in item["expected_sources"]
                ]
                auto_citation = (
                    all(citation_checks) if citation_checks else False
                )
                auto_refusal = ""
            else:
                auto_citation = ""
                auto_refusal = refusal_signal(answer)

            rows.append({
                "id": item["id"],
                "question": item["question"],
                "answerable": item["answerable"],
                "turkish_query": turkish_query,
                "expected_answer_points": json.dumps(
                    item["expected_answer_points"], ensure_ascii=False
                ),
                "expected_sources": json.dumps(
                    item["expected_sources"], ensure_ascii=False
                ),
                "retrieved_sources": json.dumps(
                    retrieved_sources, ensure_ascii=False
                ),
                "generated_answer": answer,
                "auto_citation_match": auto_citation,
                "auto_refusal_signal": auto_refusal,
                "answer_accuracy": "",
                "citation_accuracy": "",
                "refusal_accuracy": "",
                "reviewer_notes": ""
            })

            save_results(rows)
            print("Saved result.")
            print("Answer preview:", answer[:350].replace("\n", " "), "...")

        except Exception as exc:
            rows.append({
                "id": item["id"],
                "question": item["question"],
                "answerable": item["answerable"],
                "turkish_query": "",
                "expected_answer_points": json.dumps(
                    item["expected_answer_points"], ensure_ascii=False
                ),
                "expected_sources": json.dumps(
                    item["expected_sources"], ensure_ascii=False
                ),
                "retrieved_sources": "",
                "generated_answer": f"ERROR: {exc}",
                "auto_citation_match": "",
                "auto_refusal_signal": "",
                "answer_accuracy": "",
                "citation_accuracy": "",
                "refusal_accuracy": "",
                "reviewer_notes": "Execution error; rerun this question."
            })
            save_results(rows)
            print("ERROR:", exc)

    print(f"\nEvaluation run finished. Results: {RESULTS_PATH}")
    print("Fill the manual grading columns in the CSV before calculating final metrics.")


if __name__ == "__main__":
    main()
