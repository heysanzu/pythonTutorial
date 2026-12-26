import hashlib
import uuid

print(uuid.uuid5(uuid.NAMESPACE_DNS, "python.org"))
print(hashlib.sha256(b"hello").hexdigest())
print(hashlib.md5(b"hello").hexdigest())
