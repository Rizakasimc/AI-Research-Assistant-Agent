
from pypdf import PdfReader


def read_research_pdf(file_path):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


if __name__ == "__main__":

    file_path = input("Enter PDF file path: ")

    content = read_research_pdf(file_path)

    print("\n===== PDF CONTENT =====\n")
    print(content[:5000])
