# File Handling

Use `with open(path, mode)` so the file closes automatically.

## Modes
`r` read, `w` write (overwrite), `a` append, `b` binary, `x` create only.

## Tips
- Use `pathlib.Path` for paths.
- Read big files line by line.
- Always set `encoding="utf-8"` for text.
