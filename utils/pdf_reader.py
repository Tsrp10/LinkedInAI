from PyPDF2 import PdfReader


def extract_resume_text(uploaded_file):

    text = ""

    pdf = PdfReader(uploaded_file)

    for page in pdf.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text