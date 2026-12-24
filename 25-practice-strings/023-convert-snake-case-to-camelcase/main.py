def to_camel(name):
    first, *rest = name.split("_")
    return first + "".join(w.title() for w in rest)

def to_snake(name):
    return "".join("_" + c.lower() if c.isupper() else c for c in name)

print(to_camel("user_first_name"), to_snake("userFirstName"))
print(to_camel("total_price_with_tax"), to_snake("isLoggedIn"))
