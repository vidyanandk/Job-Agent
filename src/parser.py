from pypdf import PdfReader

def extract_resume_text(path):
    reader = PdfReader(path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text

if __name__ == "__main__":
    resume_text = extract_resume_text("../data/NITJ_26.pdf")
    print(resume_text)