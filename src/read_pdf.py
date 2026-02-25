from pypdf import PdfReader
from pathlib import Path

PDF_DIR = Path("data/pdfs")
pdf_files = list(PDF_DIR.glob("*.pdf"))

if not pdf_files:
    print("No PDF found.")
    exit()

for pdf_path in pdf_files:
    print("Trying:", pdf_path.name)
    try:
        reader = PdfReader(pdf_path)

        text = ""
        for page in reader.pages[:2]:
            if page.extract_text():
                text += page.extract_text()

        print("\n--- Preview ---\n")
        print(text[:500])
        break

    except Exception as e:
        print("Skipped (broken PDF):", pdf_path.name)