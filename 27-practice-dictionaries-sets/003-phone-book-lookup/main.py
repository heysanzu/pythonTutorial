book = {}
book["Ana"] = "98100 11111"
book["Raj"] = "98100 22222"
print(book.get("Ana"), book.get("Zoe", "not found"))
del book["Raj"]
print(book)
