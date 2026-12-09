# This service loads and applies the locally trained resume classifier.
import joblib
from services.interfaces import IClassifier
from data.text_cleaning import clean_text


class ClassifierService(IClassifier):
    def __init__(self, model_path):
        self.model = joblib.load(model_path)

    def classify(self, text: str) -> str:
        if not text or not text.strip():
            raise ValueError("Resume text is required")
        return str(self.model.predict([clean_text(text)])[0])
