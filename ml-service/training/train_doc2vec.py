# This script trains a local Doc2Vec model on resumes and job descriptions.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
from gensim.models.doc2vec import Doc2Vec, TaggedDocument
from config import RESUME_CSV, JOBS_CSV, DOC2VEC_MODEL
from data.loader import load_resume_data
from data.text_cleaning import clean_text


def main():
    resumes, duplicates = load_resume_data(RESUME_CSV)
    jobs = pd.read_csv(JOBS_CSV)
    corpus = list(resumes["ResumeText"]) + list(jobs["description"])
    documents = [
        TaggedDocument(clean_text(text).split(), [f"DOC_{index}"])
        for index, text in enumerate(corpus)
    ]
    model = Doc2Vec(documents=documents, vector_size=100, window=5,
                    min_count=2, workers=4, epochs=20, seed=42)
    DOC2VEC_MODEL.parent.mkdir(parents=True, exist_ok=True)
    model.save(str(DOC2VEC_MODEL))
    print(f"Trained Doc2Vec on {len(documents)} documents")
    print(f"Duplicates removed first: {duplicates}")


if __name__ == "__main__":
    main()
