codes = {"IN": "India", "US": "United States", "FR": "France", "BR": "Brazil"}

def key_for(mapping, wanted):
    return next((k for k, v in mapping.items() if v == wanted), None)

print(key_for(codes, "France"))
print(key_for(codes, "Mars"))

reverse = {v: k for k, v in codes.items()}
print(reverse["Brazil"])
