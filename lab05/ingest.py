import sys
from pathlib import Path

HERE = Path(__file__).parent
DOCS = HERE / "docs"


def split(text, size=500, overlap=100):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks


def load_chunks(size=500, overlap=100):
    chunks = []
    for path in sorted(DOCS.iterdir()):
        if path.suffix in (".md", ".txt"):
            pieces = split(path.read_text(encoding="utf-8"), size, overlap)
            print(f"{path.name}: {len(pieces)} chunks")
            chunks += [{"source": path.name, "text": piece} for piece in pieces]
    return chunks


if __name__ == "__main__":
    load_chunks()