"""Main application for the regulation assistant."""

from app.retrieval import search_regulations

from app.claude_client import (
    translate_question,
    generate_regulation_answer,
    verify_answer_citations
)

from app.review import (
    add_to_review_queue,
    review_pending
)


# Screening threshold, not a calibrated probability.
CONFIDENCE_THRESHOLD = 0.20


def is_citation_verified(verification):
    """Check whether Agent 4 explicitly returned VERIFIED."""

    first_line = verification.strip().splitlines()[0].upper()

    return (
        first_line.startswith("STATUS:")
        and "VERIFIED" in first_line
        and "NEEDS REVIEW" not in first_line
    )


def main():

    print("\n===================================")
    print("  REGULATION QUESTION-ANSWERING")
    print("===================================")
    print("Ask your question in English.")
    print("Type 'review' to open the human review queue.")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("Your question: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if question.lower() == "review":
            review_pending()
            continue

        if not question:
            print("Please enter a question.\n")
            continue

        try:
            # Agent 1: Translate the question
            print("\n[Agent 1] Translating question...")

            turkish_question = translate_question(question)

            print("Turkish query:", turkish_question)

            if (
                not turkish_question
                or turkish_question.lower()
                == "no text response was returned."
            ):
                print("Translation failed. Please try again.")
                continue

            # Agent 2: Retrieve relevant articles locally
            print("\n[Agent 2] Searching regulations...")

            retrieved_articles = search_regulations(
                turkish_question,
                top_k=5
            )

            if not retrieved_articles:
                print("No regulation articles were retrieved.")
                continue

            top_score = retrieved_articles[0]["score"]

            print("Top retrieval score:", top_score)

            # Agent 3: Generate the legal answer
            print("\n[Agent 3] Generating answer...")

            answer = generate_regulation_answer(
                question,
                retrieved_articles
            )

            # Agent 4: Verify citations before showing final status
            print("\n[Agent 4] Verifying citations...")

            verification = verify_answer_citations(
                question,
                answer,
                retrieved_articles
            )

            print("\nCITATION VERIFICATION")
            print("=" * 60)
            print(verification)

            # R6: Human approval checkpoint
            high_retrieval_score = (
                top_score >= CONFIDENCE_THRESHOLD
            )

            citations_verified = is_citation_verified(
                verification
            )

            if high_retrieval_score and citations_verified:

                print("\n" + "=" * 60)
                print("ANSWER STATUS: HIGH CONFIDENCE")
                print("CITATION STATUS: VERIFIED")
                print("=" * 60)
                print(answer)

            else:

                review_id = add_to_review_queue(
                    question,
                    turkish_question,
                    retrieved_articles,
                    answer,
                    verification
                )

                print("\n" + "=" * 60)
                print("ANSWER STATUS: PENDING HUMAN APPROVAL")
                print("=" * 60)
                print("Reason:")

                if not high_retrieval_score:
                    print(
                        "- Top retrieval score is below "
                        f"{CONFIDENCE_THRESHOLD}."
                    )

                if not citations_verified:
                    print(
                        "- Citations were not explicitly verified."
                    )

                print("\nReview ID:", review_id)
                print("Draft saved to review_queue.csv.")
                print("The answer is not approved yet.")

                # Give the human reviewer an immediate opportunity
                # to approve, reject or leave the answer pending.
                review_pending()

            print("\n" + "=" * 60)

        except Exception as error:
            print("\nAn error occurred:", error)


if __name__ == "__main__":
    main()