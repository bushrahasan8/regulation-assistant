"""Rerun only Q01, Q02, Q08, Q30, Q40. Original results are never modified."""
import csv
import json
from pathlib import Path

from app.retrieval import search_regulations
from app.claude_client import translate_question, generate_regulation_answer

IDS = ["Q01", "Q02", "Q08", "Q30", "Q40"]
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "rerun_results.csv"
FIELDS = ["id", "question", "turkish_query", "expected_article_in_top5",
          "top_score", "retrieved_sources", "generated_answer",
          "answer_accuracy", "citation_accuracy", "reviewer_notes"]

questions = json.loads((ROOT / "evaluation_questions.json").read_text(encoding="utf-8"))

done = set()
if OUT.exists():
    with open(OUT, newline="", encoding="utf-8-sig") as f:
        done = {row["id"] for row in csv.DictReader(f)}
else:
    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        csv.DictWriter(f, fieldnames=FIELDS).writeheader()

for item in questions:
    if item["id"] not in IDS or item["id"] in done:
        continue  # already saved, so you do not pay twice
    try:
        turkish = translate_question(item["question"])
        print(item["id"], turkish)
        found = search_regulations(turkish, top_k=5)
        answer = generate_regulation_answer(item["question"], found)
    except Exception as error:
        print(item["id"], "FAILED:", error)
        break  # stop early to protect your credits

    top5 = {(r["document_name"], r["article_label"].replace("Normal ", "")) for r in found}
    hit = all((s["document"], s["article"]) in top5 for s in item["expected_sources"])
    row = {
        "id": item["id"],
        "question": item["question"],
        "turkish_query": turkish,
        "expected_article_in_top5": hit,
        "top_score": found[0]["score"],
        "retrieved_sources": json.dumps(
            [[r["document_name"], r["article_label"], r["score"]] for r in found],
            ensure_ascii=False),
        "generated_answer": answer,
    }
    with open(OUT, "a", newline="", encoding="utf-8-sig") as f:
        csv.DictWriter(f, fieldnames=FIELDS).writerow(row)
    print(item["id"], "saved. Expected article in top 5:", hit)