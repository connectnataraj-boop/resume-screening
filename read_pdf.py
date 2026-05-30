from pypdf import PdfReader


def pdf_reader(file):
    try:
        reader = PdfReader(file)
        pages = [page.extract_text()
                 for page in reader.pages if page.extract_text()]
        return "\n".join(pages).strip()
    except Exception as e:
        return f"Error reading PDF: {str(e)}"
