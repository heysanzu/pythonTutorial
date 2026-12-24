def truncate(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit - 3].rsplit(" ", 1)[0]
    return cut + "..."

sample = "Python is a versatile language used for web, data science and automation"
for limit in (20, 40, 100):
    print(truncate(sample, limit))
