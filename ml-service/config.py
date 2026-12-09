# This file defines shared paths and constants for the ML service.
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = ROOT.parent
DATASET_DIR = PROJECT_ROOT / "dataset"
RESUME_CSV = DATASET_DIR / "resume.csv"
JOBS_CSV = DATASET_DIR / "seed_jobs.csv"
MODELS_DIR = ROOT / "models"
REPORTS_DIR = ROOT / "reports"
SKILLS_FILE = ROOT / "data" / "skills.txt"
CLASSIFIER_MODEL = MODELS_DIR / "category_classifier.joblib"
DOC2VEC_MODEL = MODELS_DIR / "doc2vec.model"
MATCH_MODEL = MODELS_DIR / "match_model.joblib"
TFIDF_MATCH_MODEL = MODELS_DIR / "pair_tfidf.joblib"
