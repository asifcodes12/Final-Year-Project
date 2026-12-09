# This service calculates match features and predicts the match percentage.
import joblib
import numpy as np
from gensim.models.doc2vec import Doc2Vec
from data.text_cleaning import clean_text
from services.interfaces import IMatcher


class MatcherService(IMatcher):
    def __init__(self, model_path, tfidf_path, doc2vec_path, skill_extractor):
        self.model = joblib.load(model_path)
        self.tfidf = joblib.load(tfidf_path)
        self.doc2vec = Doc2Vec.load(str(doc2vec_path))
        self.skills = skill_extractor

    def match(self, resume_text: str, job_text: str, category: str, job_category: str) -> dict:
        resume_clean = " ".join(resume_text.lower().split())
        job_clean = " ".join(job_text.lower().split())
        resume_vector = self.tfidf.transform([resume_clean])
        job_vector = self.tfidf.transform([job_clean])
        numerator = float((resume_vector @ job_vector.T).toarray()[0][0])
        denominator = float(np.linalg.norm(resume_vector.toarray()) * np.linalg.norm(job_vector.toarray()))
        tfidf_similarity = numerator / denominator if denominator else 0.0
        resume_vector = self.doc2vec.infer_vector(clean_text(resume_text).split())
        job_vector = self.doc2vec.infer_vector(clean_text(job_text).split())
        doc_denominator = float(np.linalg.norm(resume_vector) * np.linalg.norm(job_vector))
        doc2vec_similarity = float(resume_vector.dot(job_vector) / doc_denominator) if doc_denominator else 0.0
        resume_skills = set(self.skills.extract(resume_text))
        job_skills = set(self.skills.extract(job_text))
        overlap = len(resume_skills & job_skills) / max(len(job_skills), 1)
        category_match = 1 if category.lower() == job_category.lower() else 0
        features = np.array([[tfidf_similarity, doc2vec_similarity, overlap, category_match]])
        if hasattr(self.model, "predict_proba"):
            score = float(self.model.predict_proba(features)[0][1])
        else:
            score = float(self.model.predict(features)[0])
        matched = sorted(resume_skills & job_skills, key=str.lower)
        missing = sorted(job_skills - resume_skills, key=str.lower)
        return {
            "matchScore": round(score * 100, 2),
            "matchedSkills": matched,
            "missingSkills": missing,
        }
