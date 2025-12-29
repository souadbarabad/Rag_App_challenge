import os
import pickle
import faiss
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer

DATA_PATH = "../documents"
VECTORSTORE_PATH = "vectorstore"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def load_documents():
    print("Loading documents...")
    texts = []

    for file in os.listdir(DATA_PATH):
        path = os.path.join(DATA_PATH, file)

        if file.endswith(".pdf"):
            reader = PdfReader(path)
            for page in reader.pages:
                texts.append(page.extract_text())

        elif file.endswith(".txt"):
            with open(path, "r", encoding="utf-8") as f:
                texts.append(f.read())

    return texts


def create_chunks(texts):
    print("Creating chunks...")
    chunks = []

    for text in texts:
        start = 0
        while start < len(text):
            end = start + CHUNK_SIZE
            chunks.append(text[start:end])
            start = end - CHUNK_OVERLAP

    return chunks


def create_embeddings(chunks):
    print("Generating embeddings...")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(chunks, show_progress_bar=True)
    return embeddings


def create_faiss_index(embeddings, chunks):
    print("Creating FAISS index...")

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    os.makedirs(VECTORSTORE_PATH, exist_ok=True)

    faiss.write_index(index, f"{VECTORSTORE_PATH}/index.faiss")

    with open(f"{VECTORSTORE_PATH}/chunks.pkl", "wb") as f:
        pickle.dump(chunks, f)


def main():
    texts = load_documents()
    chunks = create_chunks(texts)
    embeddings = create_embeddings(chunks)
    create_faiss_index(embeddings, chunks)

    print("Ingestion Complete!")


if __name__ == "__main__":
    main()
