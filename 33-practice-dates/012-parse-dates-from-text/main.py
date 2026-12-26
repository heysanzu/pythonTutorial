from datetime import datetime

def parse(text):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%B %d, %Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    return None

for text in ("2026-12-25", "25/12/2026", "December 25, 2026", "soon"):
    print(text, "->", parse(text))
