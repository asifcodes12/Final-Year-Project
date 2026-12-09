# This service extracts text from uploaded PDF files.
import pdfplumber
from services.interfaces import IResumeParser


class PdfParserService(IResumeParser):
    def parse(self, file_stream) -> str:
        text = []
        with pdfplumber.open(file_stream) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text() or ""
                text.append(page_text)
        return "\n".join(text).strip()
