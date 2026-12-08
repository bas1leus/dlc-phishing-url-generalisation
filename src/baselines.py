"""Classical baseline: character n-gram TF-IDF + logistic regression."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


def train_tfidf(urls_train, y_train, seed=0, ngram=(2, 5), max_features=300_000):
    model = make_pipeline(
        TfidfVectorizer(analyzer="char", ngram_range=ngram, min_df=2,
                        max_features=max_features, sublinear_tf=True, lowercase=False),
        LogisticRegression(max_iter=2000, C=4.0, random_state=seed),
    )
    model.fit(urls_train, y_train)
    return model


def predict_tfidf(model, urls):
    return model.predict_proba(urls)[:, 1]
