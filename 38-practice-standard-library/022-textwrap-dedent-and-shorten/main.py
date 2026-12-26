import textwrap

text = """
    first line
      indented
    last line
"""
print(textwrap.dedent(text).strip())
print(textwrap.shorten("Python is a popular and readable programming language", width=30, placeholder="..."))
