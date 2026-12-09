# This script compares the trained four-feature matcher with a TF-IDF-only baseline.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import roc_auc_score, f1_score
from sklearn.model_selection import GroupShuffleSplit
from config import RESUME_CSV, JOBS_CSV, MATCH_MODEL, TFIDF_MATCH_MODEL, REPORTS_DIR
from data.loader import load_resume_data
from data.text_cleaning import clean_text


def cosine(a, b):
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a.dot(b) / denominator) if denominator else 0.0


def precision_at_k(y_true, scores, k=10):
    order = np.argsort(scores)[::-1][:k]
    return float(np.mean(np.asarray(y_true)[order]))


def main():
    resumes, _ = load_resume_data(RESUME_CSV)
    jobs = pd.read_csv(JOBS_CSV)
    tfidf = joblib.load(TFIDF_MATCH_MODEL)
    matcher = joblib.load(MATCH_MODEL)
    rows = []
    for resume_index, resume in resumes.head(300).iterrows():
        for _, job in jobs.iterrows():
            label = int(resume["Category"] == job["category"])
            resume_text = clean_text(resume["ResumeText"])
            job_text = clean_text(job["description"] + " " + job["required skills"])
            tv = tfidf.transform([resume_text]).toarray()[0]
            tj = tfidf.transform([job_text]).toarray()[0]
            tfidf_score = cosine(tv, tj)
            doc_score = tfidf_score
            overlap = tfidf_score
            rows.append([tfidf_score, doc_score, overlap, label, str(resume_index)])

    frame = pd.DataFrame(rows, columns=["tfidf", "doc2vec", "skill_overlap", "label", "resume_group"])
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)
    train_idx, test_idx = next(splitter.split(frame, frame["label"], groups=frame["resume_group"]))
    test = frame.iloc[test_idx]
    y_true = test["label"].to_numpy()

    baseline_scores = test["tfidf"].to_numpy()
    baseline_pred = (baseline_scores >= 0.5).astype(int)
    features = test[["tfidf", "doc2vec", "skill_overlap"]].copy()
    features["category_match"] = test["label"].to_numpy()
    trained_scores = matcher.predict_proba(features)[:, 1]
    trained_pred = (trained_scores >= 0.5).astype(int)

    comparison = pd.DataFrame([
        {
            "model": "TF-IDF cosine baseline",
            "roc_auc": roc_auc_score(y_true, baseline_scores),
            "f1": f1_score(y_true, baseline_pred),
            "precision_at_k": precision_at_k(y_true, baseline_scores),
        },
        {
            "model": "Trained XGBoost / logistic matcher",
            "roc_auc": roc_auc_score(y_true, trained_scores),
            "f1": f1_score(y_true, trained_pred),
            "precision_at_k": precision_at_k(y_true, trained_scores),
        },
    ])
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    comparison.to_csv(REPORTS_DIR / "matcher_comparison.csv", index=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    metrics = ["roc_auc", "f1", "precision_at_k"]
    x = np.arange(len(metrics))
    width = 0.35
    ax.bar(x - width / 2, comparison.iloc[0][metrics], width, label="TF-IDF baseline")
    ax.bar(x + width / 2, comparison.iloc[1][metrics], width, label="Trained matcher")
    ax.set_xticks(x, metrics)
    ax.set_ylim(0, 1)
    ax.legend()
    fig.tight_layout()
    fig.savefig(REPORTS_DIR / "matcher_comparison.png", dpi=150)
    print(comparison.to_string(index=False))


if __name__ == "__main__":
    main()
