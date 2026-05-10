import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer


def get_top_keywords(text_series, n=20):
    """
    Extract top keywords and phrases from text using CountVectorizer.
    """
    vectorizer = CountVectorizer(
        stop_words="english",
        max_features=1000,
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(text_series.dropna())
    words = vectorizer.get_feature_names_out()
    counts = matrix.sum(axis=0).A1

    result = pd.DataFrame({
        "keyword": words,
        "count": counts
    }).sort_values("count", ascending=False)

    return result.head(n)


def get_top_tfidf_terms(text_series, n=20):
    """
    Extract important terms from text using TF-IDF.
    """
    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=1000,
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(text_series.dropna())
    words = vectorizer.get_feature_names_out()
    scores = matrix.sum(axis=0).A1

    result = pd.DataFrame({
        "term": words,
        "tfidf_score": scores
    }).sort_values("tfidf_score", ascending=False)

    return result.head(n)