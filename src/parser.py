import pdfplumber


def extract_text_from_pdf(file_path):
    text_parts = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            extracted_text = page.extract_text() or ""
            if extracted_text:
                text_parts.append(extracted_text)

    return "\n".join(text_parts)
