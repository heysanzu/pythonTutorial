import hashlib

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 10000).hex()

salt1, salt2 = b"salt-one-xx", b"salt-two-yy"
print(hash_password("secret", salt1)[:32])
print(hash_password("secret", salt2)[:32])
print(hash_password("secret", salt1) == hash_password("secret", salt1))
