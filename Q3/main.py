from __future__ import annotations

from pathlib import Path

import faiss
import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parent
PDF_DIR = BASE_DIR / "documentos"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150


def load_pdfs(folder_path: Path):
    documents = []
    for pdf_path in sorted(folder_path.glob("*.pdf")):
        reader = PdfReader(str(pdf_path))
        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""
            page_text = " ".join(page_text.split())
            if page_text:
                documents.append(
                    {
                        "file": pdf_path.name,
                        "page": page_number,
                        "text": page_text,
                    }
                )
    return documents


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(text):
            break
        start = max(0, end - chunk_overlap)
    return chunks


def generate_embeddings(chunks, model):
    return model.encode(chunks, convert_to_numpy=True, normalize_embeddings=True)


def create_faiss_index(embeddings):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    return index


def build_chunks_and_metadata(docs):
    all_chunks = []
    metadata = []

    for doc in docs:
        chunks = chunk_text(doc["text"])
        for i, chunk in enumerate(chunks, start=1):
            all_chunks.append(chunk)
            metadata.append(
                {
                    "file": doc["file"],
                    "page": doc["page"],
                    "chunk_index": i,
                    "text": chunk,
                }
            )

    return all_chunks, metadata


def semantic_search(query, model, index, chunks, metadata, top_k=5):
    query_embedding = model.encode([query], convert_to_numpy=True, normalize_embeddings=True)
    scores, indices = index.search(query_embedding, top_k)

    results = []
    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue
        results.append(
            {
                "score": float(score),
                "chunk": chunks[idx],
                "metadata": metadata[idx],
            }
        )

    return sorted(results, key=lambda item: item["score"], reverse=True)


def main():
    print("Carregando PDFs...")
    docs = load_pdfs(PDF_DIR)

    print("Gerando chunks...")
    all_chunks, metadata = build_chunks_and_metadata(docs)
    print(f"Total de chunks: {len(all_chunks)}")

    print("Carregando modelo de embeddings...")
    model = SentenceTransformer(MODEL_NAME)

    print("Gerando embeddings...")
    embeddings = generate_embeddings(all_chunks, model)

    print("Criando índice FAISS...")
    index = create_faiss_index(embeddings)

    queries = [
        "Quem publicou a primeira versão do Python?",
        "Como declarar uma função no Python?",
    ]

    for query in queries:
        print("\n" + "=" * 70)
        print(f"Pergunta: {query}")

        results = semantic_search(query, model, index, all_chunks, metadata, top_k=5)

        print("\nRespostas ordenadas pelas mais similares:")
        for i, res in enumerate(results, start=1):
            meta = res["metadata"]
            print(
                f"{i}. score={res['score']:.4f} | {meta['file']} p.{meta['page']} "
                f"trecho {meta['chunk_index']}: {res['chunk'][:220]}..."
            )


if __name__ == "__main__":
    main()
