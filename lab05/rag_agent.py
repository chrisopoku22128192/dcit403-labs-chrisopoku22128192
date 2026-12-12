import os
import sys
import json
import time
from pathlib import Path
import chromadb
from dotenv import load_dotenv
from litellm import completion, RateLimitError

load_dotenv()
MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
HERE = Path(__file__).parent
MEMORY = HERE / "memory.json"
ALLOWED_FIELDS = {"language"}
col = chromadb.PersistentClient(path=str(HERE / "db")).get_or_create_collection("clinic")

REFUSAL = "I don't have that information. Please call the clinic."
ANSWER_RULES = ("You are the help desk of Asempa Community Clinic. Answer only from the context. "
                "After each fact, cite its source file in square brackets, e.g. [opening_hours.md]. "
                f"If the context does not contain the answer, reply exactly: {REFUSAL}")
REWRITE_RULES = ("Rewrite the latest question as one standalone question, filling in anything it "
                 "refers to from the conversation. Return only the rewritten question.")


def load_memory():
    return json.loads(MEMORY.read_text(encoding="utf-8")) if MEMORY.exists() else {}


def remember(user, field, value):
    if field not in ALLOWED_FIELDS:
        raise ValueError(f"'{field}' may not be stored. Allowed: {', '.join(sorted(ALLOWED_FIELDS))}")
    memory = load_memory()
    memory.setdefault(user, {})[field] = value
    MEMORY.write_text(json.dumps(memory, indent=2), encoding="utf-8")


def retrieve(question, k=3):
    res = col.query(query_texts=[question], n_results=k)
    return [{"text": text, "source": meta["source"], "distance": round(dist, 3)}
            for text, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0])]


def llm(system, user, tries=4):
    for attempt in range(tries):
        try:
            resp = completion(model=MODEL, temperature=0,
                              messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
            return resp.choices[0].message.content.strip()
        except RateLimitError:
            wait = 15 * (attempt + 1)
            print(f"   (rate limited, waiting {wait}s)", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError("Still rate limited after retries.")


def normalise_citations(text):
    return text.replace("【", "[").replace("】", "]")


class ClinicAssistant:
    def __init__(self, k=5, user=None):
        self.k = k
        self.history = []
        self.prefs = load_memory().get(user, {}) if user else {}
        self.rules = ANSWER_RULES
        if "language" in self.prefs:
            self.rules += (f" Write the answer in {self.prefs['language']}. "
                           "Keep the file names in citations unchanged.")

    def transcript(self):
        return "\n".join(f"{turn['role']}: {turn['content']}" for turn in self.history[-6:]) or "(none)"

    def ask(self, question):
        standalone = llm(REWRITE_RULES, f"Conversation:\n{self.transcript()}\n\nLatest question: {question}") \
            if self.history else question
        hits = retrieve(standalone, self.k)
        context = "\n\n".join(f"[{hit['source']}]\n{hit['text']}" for hit in hits)
        answer = normalise_citations(
            llm(self.rules, f"Context:\n{context}\n\nHistory:\n{self.transcript()}\n\nQuestion: {standalone}"))
        self.history += [{"role": "user", "content": question}, {"role": "assistant", "content": answer}]
        return {"standalone": standalone, "sources": [hit["source"] for hit in hits], "answer": answer}


if __name__ == "__main__":
    bot = ClinicAssistant()
    questions = sys.argv[1:] or ["What time does the lab open on Saturday?",
                                 "What about Sunday?",
                                 "Can I bring my dog to the clinic?"]
    for q in questions:
        result = bot.ask(q)
        print(f"Q: {q}")
        if result["standalone"] != q:
            print(f"   rewritten: {result['standalone']}")
        print(f"   retrieved: {', '.join(result['sources'])}")
        print(f"A: {result['answer']}\n")