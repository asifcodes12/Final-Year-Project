# This Flask app exposes local PDF analysis and resume-job matching endpoints.
from io import BytesIO
from flask import Flask, request, jsonify
from flask_cors import CORS
from config import CLASSIFIER_MODEL, MATCH_MODEL, TFIDF_MATCH_MODEL, DOC2VEC_MODEL, SKILLS_FILE
from services.classifier_service import ClassifierService
from services.skill_extractor_service import SkillExtractorService
from services.matcher_service import MatcherService
from services.pdf_parser_service import PdfParserService

app = Flask(__name__)
CORS(app)
classifier = ClassifierService(CLASSIFIER_MODEL)
skill_extractor = SkillExtractorService(SKILLS_FILE)
matcher = MatcherService(MATCH_MODEL, TFIDF_MATCH_MODEL, DOC2VEC_MODEL, skill_extractor)
pdf_parser = PdfParserService()


@app.get("/health")
def health():
    return jsonify({"status": "ok", "models": "loaded"})


@app.post("/analyze")
def analyze():
    if "file" not in request.files:
        return jsonify({"error": "PDF file is required"}), 400
    uploaded = request.files["file"]
    if not uploaded.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are accepted"}), 400
    try:
        text = pdf_parser.parse(BytesIO(uploaded.read()))
        if len(text) < 20:
            return jsonify({"error": "Could not extract enough text from the PDF"}), 422
        category = classifier.classify(text)
        return jsonify({"text": text, "category": category, "skills": skill_extractor.extract(text)})
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except Exception as error:
        return jsonify({"error": "Failed to process PDF", "details": str(error)}), 500


@app.post("/match")
def match():
    body = request.get_json(silent=True) or {}
    resume_text = body.get("resumeText", "")
    job_text = body.get("jobText", "")
    category = body.get("category", "")
    job_category = body.get("jobCategory", "")
    if not resume_text or not job_text:
        return jsonify({"error": "resumeText and jobText are required"}), 400
    result = matcher.match(resume_text, job_text, category, job_category)
    result["category"] = category
    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
