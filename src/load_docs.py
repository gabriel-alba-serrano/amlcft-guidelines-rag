from pathlib import Path
from pypdf import PdfReader

def load_pdfs_from_folder(folder_path: str):
    documents = []
    folder = Path(folder_path)

    for pdf_file in folder.glob("*.pdf"):
        reader = PdfReader(str(pdf_file))
        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                documents.append({
                    "text": text,
                    "metadata": {
                        "source": pdf_file.name,
                        "page": page_num
                    }
                })
    return documents