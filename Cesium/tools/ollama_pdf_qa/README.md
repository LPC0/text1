# Ollama 本地 PDF 问答工具（最小实现）

说明：该工具链包含三个步骤：

- 从 PDF 提取分块文本（`extract_pdf.py`）
- 用 Sentence-Transformers 生成嵌入并用 FAISS 建索引（`build_index.py`）
- 查询索引并调用 Ollama CLI 生成回答（`query.py`）

安装（建议在虚拟环境中）：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r tools/ollama_pdf_qa/requirements.txt
```

示例流程：

1. 提取 PDF 文本并分块：

```powershell
python tools/ollama_pdf_qa/extract_pdf.py "path\to\file.pdf" chunks.jsonl
```

2. 生成嵌入并建立索引：

```powershell
python tools/ollama_pdf_qa/build_index.py chunks.jsonl index.faiss metadata.json --embed-model all-MiniLM-L6-v2
```

3. 提问并让 Ollama 回答（需要已安装并运行 Ollama，本示例使用 Ollama CLI）：

```powershell
python tools/ollama_pdf_qa/query.py --index index.faiss --meta metadata.json --question "你的问题是什么？" --ollama-model llama2
```

注意：如果你的 Ollama 使用 HTTP API 或不同调用方式，请在 `query.py` 中调整 `run_ollama()` 函数。
