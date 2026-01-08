import argparse
import json
from pypdf import PdfReader


def chunk_text(text, max_chars=1000, overlap=200):
    chunks = []
    start = 0
    length = len(text)
    while start < length:
        end = min(start + max_chars, length)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start = end - overlap
        if start < 0:
            start = 0
        if start >= length:
            break
    return chunks


def extract(pdf_path, out_jsonl):
    reader = PdfReader(pdf_path)
    idx = 0
    with open(out_jsonl, "w", encoding="utf-8") as f:
        for p, page in enumerate(reader.pages, start=1):
            try:
                text = page.extract_text() or ""
            except Exception:
                text = ""
            text = text.strip()
            if not text:
                continue
            chunks = chunk_text(text)
            for c in chunks:
                item = {"id": idx, "page": p, "text": c}
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
                idx += 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", help="input PDF path")
    parser.add_argument("out", help="output JSONL path for chunks")
    args = parser.parse_args()
    extract(args.pdf, args.out)


if __name__ == "__main__":
    main()
