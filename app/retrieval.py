
"""Search Turkish higher education regulations using TF-IDF."""

import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Locate the project folder and dataset
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "combined_regulations.json"


# Load regulation articles
with open(DATA_PATH, "r", encoding="utf-8") as file:
    articles = json.load(file)

#print(f"Loaded {len(articles)} regulation articles.")


# Prepare article text for searching
article_texts = [article["text"] for article in articles]

vectorizer = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1, 2),
    max_features=20000
)

article_vectors = vectorizer.fit_transform(article_texts)


def search_regulations(question, top_k=5):
    """Find the most relevant regulation articles for a question."""

    question_vector = vectorizer.transform([question])

    similarities = cosine_similarity(
        question_vector,
        article_vectors
    ).flatten()

    q = question.lower()

    def boost_article(document_prefix, article_number, amount):
        for index, article in enumerate(articles):
            if (
                article["document_name"].startswith(document_prefix)
                and article["article_number"] == article_number
                and article["article_type"] == "normal"
            ):
                similarities[index] += amount

    # Master's admission
    if (
    any(x in q for x in [
        "başvuru", "başvurmak", "başvurabilmek",
        "kabul", "koşul", "şart"
    ])
    and any(x in q for x in ["yüksek lisans", "master"])
    ):
        boost_article("lisansustu-egitim", "5", 0.30)

    # Doctoral admission
    if (
        any(x in q for x in ["başvuru", "başvurmak", "başvurabilmek"])
        and "doktora" in q
    ):
        boost_article("lisansustu-egitim", "17", 0.30)

    # Master's programme duration
    if (
        any(x in q for x in ["süre", "sürer", "kaç yıl", "kaç yarıyıl"])
        and "yüksek lisans" in q
    ):
        boost_article("lisansustu-egitim", "7", 0.30)
        boost_article("7.5.21510", "7", 0.30)

    # Cancellation of student registration
    if any(x in q for x in [
        "kaydını sild",
        "kayıt sil",
        "ilişiği kes",
        "ilişiği kesil"
    ]):
        boost_article("lisansustu-egitim", "39", 0.30)

    # Failed thesis defence
    if (
        any(x in q for x in ["başarısız", "başaramaz"])
        and any(x in q for x in ["tez", "savunma"])
    ):
        boost_article("lisansustu-egitim", "20", 0.30)
        boost_article("7.5.21510", "19", 0.30)

    # Select the highest-ranking articles

    # Targeted relevance boosts for Law No. 2547
    if (
        "yükseköğretim kurulu" in q
        and "hukuki statü" in q
    ):
        boost_article("1.5.2547", "6", 0.60)

    elif (
        "yükseköğretim kurulu" in q
        and "görevleri" in q
    ):
        boost_article("1.5.2547", "7", 0.50)

    if (
        "üniversite" in q
        and any(word in q for word in ["tanımla", "tanım", "nedir"])
    ):
        boost_article("1.5.2547", "3", 0.50)

    if (
        "yükseköğretim" in q
        and any(word in q for word in ["amaç", "amaçları"])
    ):
        boost_article("1.5.2547", "4", 0.50)

    if (
        "lisansüstü" in q
        and any(word in q for word in ["aday", "seçil", "seçim"])
    ):
        boost_article("1.5.2547", "50", 0.50)

    top_indices = similarities.argsort()[::-1][:top_k]

    results = []

    for index in top_indices:
        article = articles[index]

        results.append({
            "document_name": article["document_name"],
            "institution": article["institution"],
            "article_label": article["article_label"],
            "article_id": article["article_id"],
            "start_page": article["start_page"],
            "end_page": article["end_page"],
            "score": round(float(similarities[index]), 4),
            "text": article["text"]
        })

    return results
