text = "  Hello, Python World  "

print(text.strip())
print(text.upper(), text.lower(), text.title(), sep=" | ")
print(text.replace("Python", "Java"))
print(text.strip().split(", "))
print("-".join(["2026", "12", "25"]))
print(text.find("Python"), text.find("Rust"), text.count("o"))
print("python".startswith("py"), "python".endswith("on"), "123".isdigit(), "abc".isalpha())
print(text.strip().lower().replace(",", "").split())
print(text)
