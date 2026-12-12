from pathlib import Path
import chromadb

HERE = Path(__file__).parent
col = chromadb.PersistentClient(path=str(HERE / "db")).get_or_create_collection("clinic")


def retrieve(question, k=3):
    res = col.query(query_texts=[question], n_results=k)
    return [{"text": text, "source": meta["source"], "distance": round(dist, 3)}
            for text, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0])]


if __name__ == "__main__":
    for hit in retrieve("What time does the lab open on Saturday?"):
        print(f"[{hit['source']}] distance={hit['distance']}\n{hit['text']}\n---")