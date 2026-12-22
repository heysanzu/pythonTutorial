#!/usr/bin/env python3
"""Rebuild docs/lessons.json from the numbered section folders."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLES = {"oop": "OOP", "practice": "Practice Programs", "design": "Software Design", "cheat-sheets": "Cheat Sheets"}


def section_title(folder):
    key = folder[3:]
    return TITLES.get(key, key.replace("-", " ").title())


def topic_title(readme):
    first_line = readme.read_text(encoding="utf-8").splitlines()[0]
    return first_line.lstrip("# ").strip()


def code_files(topic):
    files = [str(f.relative_to(topic)) for f in topic.rglob("*.py")]
    return sorted(files, key=lambda name: (name != "main.py", name))


def build():
    sections = []
    folders = [p for p in ROOT.iterdir() if p.is_dir() and re.match(r"\d\d-", p.name)]
    for section in sorted(folders):
        topics = [
            {"id": t.name, "title": topic_title(t / "README.md"), "files": code_files(t)}
            for t in sorted(section.iterdir())
            if t.is_dir() and (t / "README.md").exists()
        ]
        if topics:
            sections.append({"id": section.name, "title": section_title(section.name), "topics": topics})

    out = ROOT / "docs" / "lessons.json"
    out.write_text(json.dumps(sections, indent=2) + "\n", encoding="utf-8")
    write_course_map(sections)

    from build_seo import build as build_pages
    build_pages()
    return sum(len(s["topics"]) for s in sections)


COURSE_HEADER = """# Python Tutorial: Zero to Hero

A step by step Python course from the first `print()` to machine learning.
Every topic has its own folder with two files:

- `README.md` explains the concept
- `main.py` has runnable code with the key ideas demonstrated

Author: [@heysanzu](https://github.com/heysanzu)
Website: https://heysanzu.github.io/pythonTutorial/ (includes an in-browser Python IDE)

## How to use

```
git clone https://github.com/heysanzu/pythonTutorial.git
cd pythonTutorial
python -m venv venv
source venv/bin/activate        # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
cd 01-basics/01-hello-world
python main.py
```

Go in order. Read the README, run the code, change it, break it, fix it.
New practice programs are added to `11-practice/` every day.

## Course map

This list is generated automatically by `scripts/build_manifest.py`.
"""


def write_course_map(sections):
    lines = [COURSE_HEADER]
    for section in sections:
        lines.append(f"\n### {section['id'][:2]} {section['title']}\n")
        for number, topic in enumerate(section["topics"], start=1):
            lines.append(f"{number}. [{topic['title']}]({section['id']}/{topic['id']})")
    lines.append("\n## Requirements\n")
    lines.append("Python 3.10 or newer. Data science and machine learning topics need the libraries in `requirements.txt`.\n")
    (ROOT / "COURSE.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    print(f"{build()} topics in manifest")
