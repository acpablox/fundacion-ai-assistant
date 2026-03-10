import os
from langchain.document_loaders import PyPDFLoader
from config import DOCUMENTS_PATH


def load_documents():

    docs = []

    for file in os.listdir(DOCUMENTS_PATH):

        if file.endswith(".pdf"):

            path = os.path.join(DOCUMENTS_PATH, file)

            loader = PyPDFLoader(path)

            pages = loader.load()

            docs.extend(pages)

    return docs


if __name__ == "__main__":

    documents = load_documents()

    print(f"Se cargaron {len(documents)} páginas")