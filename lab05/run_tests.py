import re
import sys
from pathlib import Path
from rag_agent import ClinicAssistant

HERE = Path(__file__).parent
OUT = HERE / "evidence" / (sys.argv[1] if len(sys.argv) > 1 else "results.md")


def clean(text):
    return " ".join(text.replace("|", "/").split())


lines = (HERE / "tests" / "questions.md").read_text(encoding="utf-8").splitlines()
questions = [re.sub(r"^\d+\.\s*", "", line).strip() for line in lines if re.match(r"^\d+\.", line)]

rows = ["| # | Question | Answer | Cited | Retrieved | Correct? | Grounded? |",
        "|---|---|---|---|---|---|---|"]
for number, question in enumerate(questions, 1):
    result = ClinicAssistant().ask(question)
    cited = ", ".join(sorted(set(re.findall(r"\[([\w.-]+\.(?:md|txt))\]", result["answer"])))) or "none"
    retrieved = ", ".join(dict.fromkeys(result["sources"]))
    print(f"{number}. {question}\n   cited: {cited} | retrieved: {retrieved}\n   {result['answer']}\n")
    rows.append(f"| {number} | {clean(question)} | {clean(result['answer'])} | {cited} | {retrieved} |  |  |")

OUT.write_text("\n".join(rows) + "\n", encoding="utf-8")
print("Saved", OUT)