import pymupdf


def extract_text_from_pdf(pdf_file):
    """
    Extract text from an uploaded PDF resume.

    Parameters:
        pdf_file: PDF file uploaded through Streamlit

    Returns:
        str: Extracted text from the PDF
    """

    try:
        # Read uploaded PDF
        pdf_bytes = pdf_file.read()

        # Open PDF using PyMuPDF
        pdf_document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        text = ""

        # Extract text from every page
        for page in pdf_document:
            text += page.get_text() + "\n"

        pdf_document.close()

        return text.strip()

    except Exception as e:
        return f"Error extracting PDF text: {str(e)}"