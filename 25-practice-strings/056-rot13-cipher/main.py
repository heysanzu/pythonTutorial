import codecs

secret = codecs.encode("Hello, World!", "rot13")
print(secret)
print(codecs.decode(secret, "rot13"))
