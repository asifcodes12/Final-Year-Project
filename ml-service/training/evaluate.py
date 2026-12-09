# This script prints metrics and creates the classifier and matcher reports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import joblib
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay
from sklearn.model_selection import train_test_split
from config import RESUME_CSV, CLASSIFIER_MODEL, REPORTS_DIR
from data.loader import load_resume_data
from data.text_cleaning import clean_text


def main():
    frame, duplicates = load_resume_data(RESUME_CSV)
    frame["CleanText"] = frame["ResumeText"].map(clean_text)
    _, X_test, _, y_test = train_test_split(
        frame["CleanText"], frame["Category"], test_size=0.20,
        random_state=42, stratify=frame["Category"])
    model = joblib.load(CLASSIFIER_MODEL)
    predicted = model.predict(X_test)
    report = classification_report(y_test, predicted, zero_division=0, output_dict=True)
    report_frame = pd.DataFrame(report).transpose()
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    report_frame.to_csv(REPORTS_DIR / "classifier_metrics.csv")

    cm = confusion_matrix(y_test, predicted, labels=sorted(frame["Category"].unique()))
    fig, ax = plt.subplots(figsize=(14, 12))
    ConfusionMatrixDisplay(cm, display_labels=sorted(frame["Category"].unique())).plot(
        ax=ax, xticks_rotation=90, cmap="Blues", colorbar=False)
    fig.tight_layout()
    fig.savefig(REPORTS_DIR / "confusion_matrix.png", dpi=150)
    print(classification_report(y_test, predicted, zero_division=0))
    print(f"Dedupe: removed {duplicates} duplicate resumes")


if __name__ == "__main__":
    main()
