import fitz  # PyMuPDF


def extract_text_from_pdf(file):
    """
    Extract text from an uploaded PDF resume.

    Parameters:
        file: Streamlit UploadedFile object

    Returns:
        str: Extracted and cleaned text
    """

    pdf_bytes = file.read()

    document = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text.strip()

