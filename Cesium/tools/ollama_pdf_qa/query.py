import argparse
import json
import subprocess
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss


def load_meta(meta_path):
    with open(meta_path, "r", encoding="utf-8") as f:
        return json.load(f)


def run_ollama_cli(model_name, prompt):
    # 使用 Ollama CLI 调用模型（需本地已安装并可通过 `ollama` 访问）
    try:
        p = subprocess.run(["ollama", "run", model_name, "--prompt", prompt], capture_output=True, text=True, check=True)
        return p.stdout
    except subprocess.CalledProcessError as e:
        return e.stdout + "\n" + e.stderr


def query(index_path, meta_path, question, embed_model_name, top_k, ollama_model):
    index = faiss.read_index(index_path)
    meta = load_meta(meta_path)
    model = SentenceTransformer(embed_model_name)
    q_emb = model.encode([question], convert_to_numpy=True)
    q_emb = q_emb.astype('float32')
    faiss.normalize_L2(q_emb)
    D, I = index.search(q_emb, top_k)
    contexts = []
    for idx in I[0]:
        if idx < 0 or idx >= len(meta):
            continue
        contexts.append(meta[idx])

    prompt_parts = ["你是一个基于文档的问答助手。只使用下面提供的上下文来回答问题，并在可能的情况下标注出处（页码）。\n\n上下文："]
    for c in contexts:
        prompt_parts.append(f"[页 {c.get('page')}] {c.get('text')}\n")
    prompt_parts.append("\n问题：" + question + "\n请基于上下文给出简洁回答并注明来源页码。")
    prompt = "\n".join(prompt_parts)

    resp = run_ollama_cli(ollama_model, prompt)
    return resp


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", required=True)
    parser.add_argument("--meta", required=True)
    parser.add_argument("--question", required=True)
    parser.add_argument("--embed-model", default="all-MiniLM-L6-v2")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--ollama-model", default="llama2")
    args = parser.parse_args()

    out = query(args.index, args.meta, args.question, args.embed_model, args.top_k, args.ollama_model)
    print(out)


if __name__ == "__main__":
    main()
