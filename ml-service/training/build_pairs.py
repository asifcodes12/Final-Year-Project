# This script builds weak-labelled resume-job pairs and a manual test template.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
from config import DATASET_DIR, REPORTS_DIR


def infer_category(title: str) -> str:
    mapping = {
        "INFORMATION-TECHNOLOGY": ["software", "developer", "engineer", "cloud", "data"],
        "FINANCE": ["finance", "financial", "analyst"],
        "ACCOUNTANT": ["account", "payroll", "audit"],
        "HR": ["human resources", "hr ", "recruit"],
        "SALES": ["sales", "account executive"],
        "TEACHER": ["teacher", "education", "faculty"],
        "HEALTHCARE": ["nurse", "medical", "health", "clinical"],
        "ENGINEERING": ["mechanical", "civil", "electrical", "engineering"],
    }
    title_lower = title.lower()
    for category, words in mapping.items():
        if any(word in title_lower for word in words):
            return category
    return "CONSULTANT"


def main():
    jobs = pd.read_csv(DATASET_DIR / "seed_jobs.csv")
    jobs["inferred_category"] = jobs["title"].map(infer_category)
    templates = pd.DataFrame({
        "resume_text": ["Candidate resume text here"] * 40,
        "job_text": ["Job description text here"] * 40,
        "label": [""] * 40,
    })
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    templates.to_csv(REPORTS_DIR / "manual_test_pairs.csv", index=False)
    print("Prepared manual test template:", REPORTS_DIR / "manual_test_pairs.csv")


if __name__ == "__main__":
    main()
