"""Human review queue for low-confidence regulation answers."""

import csv
import json
import uuid
from datetime import datetime
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
QUEUE_PATH = PROJECT_DIR / "review_queue.csv"

FIELDNAMES = [
    "review_id",
    "created_at",
    "question",
    "turkish_query",
    "top_score",
    "retrieved_sources",
    "answer",
    "verification",
    "status",
    "reviewer_notes"
]


def load_queue():
    """Load existing review records."""
    if not QUEUE_PATH.exists():
        return []

    with open(QUEUE_PATH, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def save_queue(rows):
    """Save all review records to CSV."""
    with open(QUEUE_PATH, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


def add_to_review_queue(
    question,
    turkish_query,
    retrieved_articles,
    answer,
    verification
):
    """Save an unapproved answer for human review."""

    rows = load_queue()

    review_id = uuid.uuid4().hex[:8]

    top_score = (
        retrieved_articles[0]["score"]
        if retrieved_articles
        else 0.0
    )

    sources = [
        {
            "document": article["document_name"],
            "article": article["article_label"],
            "pages": (
                f"{article['start_page']}-{article['end_page']}"
            )
        }
        for article in retrieved_articles
    ]

    rows.append({
        "review_id": review_id,
        "created_at": datetime.now().astimezone().isoformat(
            timespec="seconds"
        ),
        "question": question,
        "turkish_query": turkish_query,
        "top_score": str(top_score),
        "retrieved_sources": json.dumps(
            sources, ensure_ascii=False
        ),
        "answer": answer,
        "verification": verification,
        "status": "PENDING",
        "reviewer_notes": ""
    })

    save_queue(rows)

    return review_id


def review_pending():
    """Allow a human reviewer to approve or reject pending answers."""

    rows = load_queue()

    pending = [
        row for row in rows
        if row["status"] == "PENDING"
    ]

    if not pending:
        print("\nThere are no pending answers to review.")
        return

    print(f"\nPending review items: {len(pending)}")

    for item in pending:

        print("\n" + "=" * 65)
        print("REVIEW ID:", item["review_id"])
        print("QUESTION:", item["question"])
        print("TURKISH QUERY:", item["turkish_query"])
        print("TOP RETRIEVAL SCORE:", item["top_score"])

        print("\nRETRIEVED SOURCES:")
        print(item["retrieved_sources"])

        print("\nDRAFT ANSWER:")
        print(item["answer"])

        print("\nCITATION VERIFICATION:")
        print(item["verification"])

        print("\nChoose a decision:")
        print("A = Approve")
        print("R = Reject")
        print("S = Skip and keep pending")

        decision = input("Your decision: ").strip().lower()

        if decision not in ["a", "r"]:
            print("Item remains pending.")
            continue

        notes = input("Reviewer notes (optional): ").strip()

        if decision == "a":
            item["status"] = "APPROVED"
            print("Answer approved.")

        else:
            item["status"] = "REJECTED"
            print("Answer rejected.")

        item["reviewer_notes"] = notes

        save_queue(rows)

    print("\nReview session finished.")
