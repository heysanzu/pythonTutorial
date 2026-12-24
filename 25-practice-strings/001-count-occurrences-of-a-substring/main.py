text = "banana bandana"
print(text.count("ana"))
count = sum(1 for i in range(len(text)) if text.startswith("ana", i))
print(count)
