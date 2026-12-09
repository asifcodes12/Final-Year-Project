# This script trains, compares, and saves the resume category classifier.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
from config import RESUME_CSV, MODELS_DIR, CLASSIFIER_MODEL
from data.loader import load_resume_data
from data.text_cleaning import clean_text


def main():
    frame, duplicates = load_resume_data(RESUME_CSV)
    frame["CleanText"] = frame["ResumeText"].map(clean_text)
    X_train, X_test, y_train, y_test = train_test_split(
        frame["CleanText"], frame["Category"], test_size=0.20,
        random_state=42, stratify=frame["Category"])

    models = {
        "Logistic Regression": Pipeline([
            ("tfidf", TfidfVectorizer(max_features=5000, sublinear_tf=True)),
            ("classifier", LogisticRegression(max_iter=2000, class_weight="balanced"))
        ]),
        "Naive Bayes": Pipeline([
            ("tfidf", TfidfVectorizer(max_features=5000, sublinear_tf=True)),
            ("classifier", MultinomialNB())
        ])
    }
    scores = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        scores[name] = accuracy_score(y_test, model.predict(X_test))
    best_name = max(scores, key=scores.get)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(models[best_name], CLASSIFIER_MODEL)
    print(f"Duplicates removed: {duplicates}")
    print("Classifier comparison:", scores)
    print(f"Best model: {best_name}")
    print(f"Saved: {CLASSIFIER_MODEL}")


if __name__ == "__main__":
    main()
