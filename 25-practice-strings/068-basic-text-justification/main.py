def justify(words, width):
    lines, line = [], []
    for w in words:
        if sum(map(len, line)) + len(w) + len(line) > width:
            lines.append(line)
            line = []
        line.append(w)
    lines.append(line)
    out = []
    for i, ws in enumerate(lines):
        if i == len(lines) - 1 or len(ws) == 1:
            out.append(" ".join(ws).ljust(width))
            continue
        gaps, spaces = len(ws) - 1, width - sum(map(len, ws))
        out.append("".join(w + " " * (spaces // gaps + (j < spaces % gaps)) for j, w in enumerate(ws[:-1])) + ws[-1])
    return out

for line in justify("this is an example of text justification done in python".split(), 20):
    print(f"|{line}|")
