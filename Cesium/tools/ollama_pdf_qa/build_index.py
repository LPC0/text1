import argparse
import json
import os
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
from tqdm import tqdm


def load_chunks(jsonl_path):
    chunks = []
    with open(jsonl_path, "r", encoding="utf-8") as f:
        for line in f:
            chunks.append(json.loads(line))
    return chunks


def build_index(chunks, embed_model_name, index_path, meta_path, batch_size=64):
    texts = [c["text"] for c in chunks]
    model = SentenceTransformer(embed_model_name)
    embeddings = []
    for i in tqdm(range(0, len(texts), batch_size), desc="Embedding"):
        batch = texts[i : i + batch_size]
        emb = model.encode(batch, convert_to_numpy=True, show_progress_bar=False)
        embeddings.append(emb)
    embeddings = np.vstack(embeddings).astype('float32')

    # normalize for cosine similarity
    faiss.normalize_L2(embeddings)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    faiss.write_index(index, index_path)

    # save metadata
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("chunks", help="input chunks jsonl")
    parser.add_argument("index", help="output faiss index path")
    parser.add_argument("meta", help="output metadata json path")
    parser.add_argument("--embed-model", default="all-MiniLM-L6-v2")
    args = parser.parse_args()

    chunks = load_chunks(args.chunks)
    os.makedirs(os.path.dirname(os.path.abspath(args.index)), exist_ok=True)
    build_index(chunks, args.embed_model, args.index, args.meta)


if __name__ == "__main__":
    main()
