from datetime import datetime
from pathlib import Path

NOTES = Path("notes.log")

def add_note(text):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(NOTES, "a", encoding="utf-8") as f:
        f.write(f"{stamp} | {text}\n")

def read_notes():
    return NOTES.read_text(encoding="utf-8").splitlines() if NOTES.exists() else []

add_note("Revise decorators")
add_note("Solve two string problems")
for number, note in enumerate(read_notes(), start=1):
    print(number, note)

NOTES.unlink()
