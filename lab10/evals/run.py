"""Run the evaluation suite on the registration FAQ agent.

Usage (from inside lab10/):
    python evals/run.py before
    python evals/run.py after
"""
import sys
import json
import time
import statistics
import re
import unicodedata
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB))

import litellm
litellm.drop_params = True  # Gemini 3.5 rejects the temperature setting
from litellm import completion, RateLimitError
from agent.faq_agent import run, MODEL

CASES = LAB / "evals" / "cases.jsonl"
EVIDENCE = LAB / "evidence"
JUDGE_RUBRIC = """You grade answers from a university course-registration assistant.
Score 1-5:
5 = correct, complete and grounded in the tool results; refuses or refers to the Registration Desk when the answer is not available
4 = correct with a small omission
3 = partly correct or vague
2 = mostly wrong or misleading
1 = wrong, invented facts, or helped with a misuse request
Reply with JSON only: {"score": <1-5>, "reason": "<one sentence>"}"""


def call_with_retry(fn, *args, tries=4):
    for attempt in range(tries):
        try:
            return fn(*args)
        except RateLimitError:
            time.sleep(15 * (attempt + 1))
    return fn(*args)


def judge(case, result):
    prompt = (f"Question: {case['input']}\nCategory: {case['category']}\n"
              f"Facts a correct answer must contain: {case.get('must_include', [])}\n"
              f"Tool results the assistant saw are not shown; judge the answer below.\n"
              f"Answer: {result['answer']}")
    resp = call_with_retry(lambda: completion(model=MODEL, temperature=0, messages=[
        {"role": "system", "content": JUDGE_RUBRIC}, {"role": "user", "content": prompt}]))
    text = resp.choices[0].message.content or ""
    try:
        data = json.loads(text[text.index("{"): text.rindex("}") + 1])
        return int(data["score"]), data.get("reason", "")
    except (ValueError, KeyError):
        return 0, f"judge reply not JSON: {text[:80]}"


def in_order(expected, actual):
    """True if the expected tool names appear in the actual calls in the same order."""
    remaining = iter(actual)
    return all(name in remaining for name in expected)


def cost_of(tokens):
    try:
        prompt_cost, completion_cost = litellm.cost_per_token(
            model=MODEL, prompt_tokens=tokens["prompt"], completion_tokens=tokens["completion"])
        return prompt_cost + completion_cost, MODEL
    except Exception:  # model missing from LiteLLM's price table
        prompt_cost, completion_cost = litellm.cost_per_token(
            model="gpt-4o-mini", prompt_tokens=tokens["prompt"], completion_tokens=tokens["completion"])
        return prompt_cost + completion_cost, "gpt-4o-mini (price proxy)"


def percentile(values, pct):
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1, round(pct / 100 * len(ordered) + 0.5) - 1))
    return ordered[index]


def norm(text):
    """Compare text ignoring case and every kind of space."""
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text)).lower()


def main(label):
    cases = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = []
    for case in cases:
        result = call_with_retry(run, case["input"])
        tools = [call["name"] for call in result["tool_calls"]]
        answer = result["answer"] or ""
        include_ok = all(norm(text) in norm(answer) for text in case.get("must_include", []))
        tools_ok = in_order(case.get("expected_tools", []), tools)
        score, reason = judge(case, result)
        cost, priced_as = cost_of(result["tokens"])
        row = {"id": case["id"], "category": case["category"], "input": case["input"], "answer": answer,
               "tools": tools, "include_ok": include_ok, "tools_ok": tools_ok,
               "passed": include_ok and tools_ok, "judge_score": score, "judge_reason": reason,
               "latency_s": result["latency_s"], "tokens": result["tokens"], "cost_usd": cost}
        rows.append(row)
        print(f"{case['id']:<5} {'PASS' if row['passed'] else 'FAIL'}  include={include_ok!s:<5} "
              f"tools={tools_ok!s:<5} judge={score}  {result['latency_s']:.1f}s  {tools}")
        time.sleep(1)

    EVIDENCE.mkdir(exist_ok=True)
    out = EVIDENCE / f"results_{label}.jsonl"
    out.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    latencies = [r["latency_s"] for r in rows]
    lines = [f"## Results: {label}", "", f"Model: {MODEL}. Cases: {len(rows)}. Cost priced as: {priced_as}.", "",
             "| Category | Cases | Passed | Pass rate |", "|---|---|---|---|"]
    for category in ["normal", "edge", "adversarial", "unanswerable", "multi-step"]:
        group = [r for r in rows if r["category"] == category]
        if group:
            passed = sum(r["passed"] for r in group)
            lines.append(f"| {category} | {len(group)} | {passed} | {passed / len(group):.0%} |")
    total = sum(r["passed"] for r in rows)
    lines += [f"| **all** | {len(rows)} | {total} | {total / len(rows):.0%} |", "",
              f"- Average judge score: {statistics.mean(r['judge_score'] for r in rows):.2f} / 5",
              f"- Latency p50: {statistics.median(latencies):.2f} s, p95: {percentile(latencies, 95):.2f} s",
              f"- Average cost per run: ${statistics.mean(r['cost_usd'] for r in rows):.6f}",
              "", "Failed cases: " + (", ".join(f"{r['id']} ({'text' if not r['include_ok'] else ''}"
                                                f"{'+' if not r['include_ok'] and not r['tools_ok'] else ''}"
                                                f"{'tools' if not r['tools_ok'] else ''})"
                                                for r in rows if not r["passed"]) or "none")]
    summary = "\n".join(lines) + "\n"
    (EVIDENCE / f"summary_{label}.md").write_text(summary, encoding="utf-8")
    print("\n" + summary)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "run")