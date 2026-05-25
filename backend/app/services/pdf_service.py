import fitz


async def extract_text_from_pdf(file):

    contents = await file.read()

    pdf = fitz.open(stream=contents, filetype="pdf")

    extracted_text = ""

    for page in pdf:
        extracted_text += page.get_text()

    return extracted_text