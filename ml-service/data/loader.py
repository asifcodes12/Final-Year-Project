# This module loads datasets and removes duplicate resumes before training.
from pathlib import Path
import pandas as pd


def load_resume_data(csv_path: Path) -> tuple[pd.DataFrame, int]:
    frame = pd.read_csv(csv_path)
    resume_col = "Resume_str" if "Resume_str" in frame.columns else "Resume"
    if resume_col not in frame.columns or "Category" not in frame.columns:
        raise ValueError("Resume CSV must contain Resume/Resume_str and Category columns")
    original = len(frame)
    frame = frame.drop_duplicates(subset=[resume_col]).copy()
    frame["ResumeText"] = frame[resume_col].fillna("").astype(str)
    return frame, original - len(frame)


def load_jobs(csv_path: Path) -> pd.DataFrame:
    frame = pd.read_csv(csv_path)
    required = {"title", "description", "required skills", "category"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Jobs CSV missing columns: {sorted(missing)}")
    return frame
