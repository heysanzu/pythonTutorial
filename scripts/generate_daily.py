#!/usr/bin/env python3
"""Ask Claude to write new practice programs, test them, and add them to queue/.

Needs the ANTHROPIC_API_KEY environment variable. Without it the script does nothing,
so the daily workflow keeps working with the programs already in the queue.

usage: python scripts/generate_daily.py [count]
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue"
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-6")
API_URL = "https://api.anthropic.com/v1/messages"

TOPICS = [
    "strings", "lists", "dictionaries and sets", "recursion", "sorting and searching", "classes and objects",
    "file handling", "dates and times", "math and number theory", "data structures", "dynamic programming",
    "regular expressions", "itertools and functools", "NumPy", "pandas", "simple games", "text processing",
    "bit manipulation", "matrices", "generators and iterators", "decorators", "error handling",
]


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def existing_titles():
    titles = set()
    for readme in ROOT.glob("*/*/README.md"):
        first = readme.read_text(encoding="utf-8").splitlines()[0]
        titles.add(slugify(first.lstrip("# ")))
    return titles


def next_number():
    numbers = [int(m.group(1)) for p in QUEUE.iterdir() if p.is_dir() and (m := re.match(r"(\d+)-", p.name))]
    published = [int(m.group(1)) for p in (ROOT / "11-practice").glob("*") if (m := re.match(r"(\d+)-", p.name))]
    return max(numbers + published + [0]) + 1


def ask(count, topic, avoid):
    prompt = (
        f"Write {count} different Python practice programs about: {topic}.\n"
        "Rules:\n"
        "- Each program is short (5 to 30 lines), complete, and prints its results.\n"
        "- No input(), no network, no randomness without a fixed seed, and leave no files behind.\n"
        "- Teach one clear idea and write it the way a patient teacher would.\n"
        f"- Do not reuse these titles: {', '.join(sorted(avoid)[:80])}\n"
        'Reply with only a JSON list of objects with keys "title", "problem", "idea" and "code".'
    )
    body = json.dumps({"model": MODEL, "max_tokens": 6000, "messages": [{"role": "user", "content": prompt}]}).encode()
    request = urllib.request.Request(
        API_URL,
        data=body,
        headers={"content-type": "application/json", "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"},
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        data = json.load(response)
    text = "".join(block.get("text", "") for block in data["content"])
    match = re.search(r"\[.*\]", text, re.S)
    return json.loads(match.group(0))


def run_twice(code, folder):
    outputs = []
    for _ in range(2):
        result = subprocess.run([sys.executable, "main.py"], cwd=folder, capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
        if result.returncode:
            return None
        outputs.append(result.stdout)
    leftovers = [p for p in folder.iterdir() if p.name not in ("main.py", "README.md")]
    if outputs[0] != outputs[1] or not outputs[0].strip() or leftovers:
        return None
    return outputs[0]


def add_program(item, number):
    folder = QUEUE / f"{number:03d}-{slugify(item['title'])}"
    folder.mkdir(parents=True)
    (folder / "main.py").write_text(item["code"].rstrip() + "\n", encoding="utf-8")
    output = run_twice(item["code"], folder)
    if output is None:
        for p in folder.iterdir():
            p.unlink()
        folder.rmdir()
        return False
    lines = output.rstrip("\n").splitlines()
    if len(lines) > 24:
        lines = lines[:22] + ["..."]
    (folder / "README.md").write_text(
        f"# {item['title']}\n\n**Problem:** {item['problem']}\n\n**Idea:** {item['idea']}\n\n## Example output\n```text\n"
        + "\n".join(lines) + "\n```\n",
        encoding="utf-8",
    )
    return True


def main():
    wanted = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is not set, skipping generation.")
        return

    QUEUE.mkdir(exist_ok=True)
    pending = sum(1 for p in QUEUE.iterdir() if p.is_dir())
    missing = wanted - pending
    if missing <= 0:
        print(f"The queue already holds {pending} programs, nothing to generate.")
        return

    titles = existing_titles()
    number, made = next_number(), 0
    day = sum(map(ord, str(next_number())))
    for attempt in range(4):
        if made >= missing:
            break
        topic = TOPICS[(day + attempt) % len(TOPICS)]
        try:
            items = ask(missing - made + 2, topic, titles)
        except Exception as error:
            print("request failed:", error)
            continue
        for item in items:
            slug = slugify(item.get("title", ""))
            if made >= missing or not slug or slug in titles or not all(k in item for k in ("title", "problem", "idea", "code")):
                continue
            if add_program(item, number):
                titles.add(slug)
                number += 1
                made += 1
                print("added", item["title"])
    print(f"generated {made} programs, queue now has {pending + made}")


if __name__ == "__main__":
    main()
