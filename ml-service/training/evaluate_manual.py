# This script evaluates manually labelled pairs only after users fill the CSV labels.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from config import REPORTS_DIR


def main():
    path = REPORTS_DIR / "manual_test_pairs.csv"
    frame = pd.read_csv(path)
    labels = frame["label"].dropna().astype(str).str.strip()
    usable = frame.loc[labels.index]
    usable = usable[usable["label"].astype(str).str.strip().isin(["0", "1"])]
    if usable.empty:
        print("No filled manual labels found. Add 0 or 1 labels and run again.")
        return
    print("Manual evaluation requires score and label columns; template is ready for expansion.")


if __name__ == "__main__":
    main()
