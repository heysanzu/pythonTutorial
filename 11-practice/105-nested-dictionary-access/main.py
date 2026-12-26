data = {"user": {"name": "Sam", "address": {"city": "Patna", "pin": "800001"}}}

def dig(mapping, *keys, default=None):
    for key in keys:
        if not isinstance(mapping, dict) or key not in mapping:
            return default
        mapping = mapping[key]
    return mapping

print(dig(data, "user", "address", "city"))
print(dig(data, "user", "phone", default="not set"))

def show(mapping, indent=0):
    for key, value in mapping.items():
        if isinstance(value, dict):
            print(" " * indent + f"{key}:")
            show(value, indent + 2)
        else:
            print(" " * indent + f"{key}: {value}")

show(data)
