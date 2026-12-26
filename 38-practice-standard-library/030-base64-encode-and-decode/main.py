import base64

encoded = base64.b64encode("Python is fun".encode())
print(encoded, base64.b64decode(encoded).decode())
print(base64.urlsafe_b64encode(b"\xff\xfe\xfd"))
