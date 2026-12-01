import os
import re
import time
import workflow

HERE = os.path.dirname(os.path.abspath(__file__))


def load_cases():
    with open(os.path.join(HERE, "tests", "complaints.md")) as f:
        text = f.read()
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        title, body = block.split("\n", 1)
        yield title.strip(), body.strip()


def run_case(complaint, use_skill):
    workflow.USE_SKILL = use_skill
    for attempt in range(3):
        try:
            return workflow.run(complaint)
        except Exception as e:
            if "RateLimit" not in type(e).__name__ or attempt == 2:
                raise
            print("  rate limit hit, waiting 60 seconds...")
            time.sleep(60)


if __name__ == "__main__":
    lines = ["# Test results: baseline vs skill", ""]
    for title, complaint in load_cases():
        print(f"Running {title} ...")
        lines += [f"## {title}", "", f"**Complaint:** {complaint}", ""]
        for label, use_skill in [("Baseline (no skill)", False), ("With skill", True)]:
            out = run_case(complaint, use_skill)
            lines += [f"### {label}",
                      f"category: {out['category']} | sentiment: {out['sentiment']} | "
                      f"team: {out['team']} | check: {out['verdict']} | revisions: {out['revisions']}",
                      "", "```", out["reply"], "```", ""]
            time.sleep(2)
    os.makedirs(os.path.join(HERE, "evidence"), exist_ok=True)
    path = os.path.join(HERE, "evidence", "test_results.md")
    with open(path, "w") as f:
        f.write("\n".join(lines))
    print("Saved", path)