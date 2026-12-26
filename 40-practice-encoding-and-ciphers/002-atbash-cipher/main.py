import string

table = str.maketrans(string.ascii_lowercase + string.ascii_uppercase, string.ascii_lowercase[::-1] + string.ascii_uppercase[::-1])
secret = "Hello, World!".translate(table)
print(secret, secret.translate(table))
