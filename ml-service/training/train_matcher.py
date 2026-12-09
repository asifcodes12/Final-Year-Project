# This script creates four-feature weak-labelled pairs and trains the match model.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import joblib
import numpy as np
import pandas as pd
from gensim.models.doc2vec import Doc2Vec
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import roc_auc_score, f1_score
from config import RESUME_CSV, JOBS_CSV, MODELS_DIR, MATCH_MODEL, TFIDF_MATCH_MODEL, DOC2VEC_MODEL
from data.loader import load_resume_data
from data.text_cleaning import clean_text


def cosine(a, b):
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a.dot(b) / denom) if denom else 0.0


def main():
    resumes, _ = load_resume_data(RESUME_CSV)
    jobs = pd.read_csv(JOBS_CSV)
    tfidf = TfidfVectorizer(max_features=5000)
    all_text = list(resumes["ResumeText"].map(clean_text)) + list(jobs["description"].map(clean_text))
    tfidf.fit(all_text)
    doc2vec = Doc2Vec.load(str(DOC2VEC_MODEL))

    rows = []
    positive_jobs = jobs.to_dict("records")
    for resume_index, resume in resumes.iterrows():
        resume_category = resume["Category"]
        positive = [j for j in positive_jobs if j["category"] == resume_category]
        negative = [j for j in positive_jobs if j["category"] != resume_category]
        selected = (positive[:3] if positive else []) + (negative[:3] if negative else [])
        for job in selected:
            resume_text = clean_text(resume["ResumeText"])
            job_text = clean_text(job["description"] + " " + job["required skills"])
            tfidf_similarity = cosine(
                tfidf.transform([resume_text]).toarray()[0],
                tfidf.transform([job_text]).toarray()[0])
            resume_vector = doc2vec.infer_vector(resume_text.split())
            job_vector = doc2vec.infer_vector(job_text.split())
            doc2vec_similarity = cosine(resume_vector, job_vector)
            resume_skills = set(resume_text.split())
            job_skills = set(str(job["required skills"]).lower().replace("|", " ").replace(",", " ").split())
            overlap = len(resume_skills & job_skills) / max(len(job_skills), 1)
            category_match = 1 if resume_category == job["category"] else 0
            label = category_match
            rows.append([tfidf_similarity, doc2vec_similarity, overlap, category_match, label, str(resume_index)])

    frame = pd.DataFrame(rows, columns=["tfidf", "doc2vec", "skill_overlap", "category_match", "label", "resume_group"])
    positive_count = int(frame["label"].sum())
    negative_count = len(frame) - positive_count
    if positive_count == 0 or negative_count == 0:
        raise RuntimeError("Weak labels produced only one class")

    splitter = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)
    train_idx, test_idx = next(splitter.split(frame, frame["label"], groups=frame["resume_group"]))
    X_train = frame.iloc[train_idx][["tfidf", "doc2vec", "skill_overlap", "category_match"]]
    X_test = frame.iloc[test_idx][["tfidf", "doc2vec", "skill_overlap", "category_match"]]
    y_train = frame.iloc[train_idx]["label"]
    y_test = frame.iloc[test_idx]["label"]

    try:
        from xgboost import XGBClassifier
        matcher = XGBClassifier(n_estimators=120, max_depth=4, learning_rate=0.08,
                                eval_metric="logloss", random_state=42)
        matcher_name = "XGBoost"
    except Exception:
        matcher = LogisticRegression(max_iter=1000, class_weight="balanced")
        matcher_name = "Logistic Regression"
    matcher.fit(X_train, y_train)

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(matcher, MATCH_MODEL)
    joblib.dump(tfidf, TFIDF_MATCH_MODEL)
    print(f"Trained {matcher_name} on {len(frame)} pairs")
    print("Match model ROC-AUC:", roc_auc_score(y_test, matcher.predict_proba(X_test)[:, 1]))
    print("Match model F1:", f1_score(y_test, matcher.predict(X_test)))


if __name__ == "__main__":
    main()
