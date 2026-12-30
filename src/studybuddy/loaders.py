from pypdf import PdfReader
import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document
from pathlib import Path


#Load pdf file
def load_pdf(file_path):
    reader = PdfReader(file_path)
    documents = []
    for page_number, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        documents.append(
            Document(
                page_content=text,
                metadata={
                    "source": file_path,
                    "page": page_number
                }
            )
        )
    return documents


# Load Text file
def load_txt(path):
    with open(path, "r", encoding="utf-8") as file:
        text = file.read()
    return [
        Document(
            page_content=text,
            metadata={"source": path}
        )
    ]


#Load webpage
def load_webpage(url):
    response = requests.get(
        url,
        timeout=20,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unnecessary webpage elements
    for element in soup(["script", "style", "nav", "footer"]):
        element.decompose()
    text = soup.get_text(separator=" ", strip=True)
    return [
        Document(
            page_content=text,
            metadata={"source": url}
        )
    ]



# Load pdf and txt file
def load_all(folder):
    documents = []
    folder_path = Path(folder)

    for file_path in folder_path.iterdir():
        if file_path.suffix.lower() == ".pdf":
            documents.extend(load_pdf(file_path))

        elif file_path.suffix.lower() == ".txt":
            documents.extend(load_txt(file_path))

    return documents




