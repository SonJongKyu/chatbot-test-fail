# --------------------------------------------------
# File: app/data_processing/pdf_loader.py
# Description: PDF 파일을 순수 텍스트로 변환
# --------------------------------------------------
from pypdf import PdfReader


def load_pdf_text(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    texts = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            texts.append(text)

    return "\n".join(texts)

