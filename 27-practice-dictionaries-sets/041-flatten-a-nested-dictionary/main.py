def flatten(d, prefix=""):
    flat = {}
    for key, value in d.items():
        name = f"{prefix}{key}"
        if isinstance(value, dict):
            flat.update(flatten(value, name + "."))
        else:
            flat[name] = value
    return flat

data = {"user": {"name": "Sam", "address": {"city": "Patna", "pin": "800001"}}, "active": True}
print(flatten(data))
