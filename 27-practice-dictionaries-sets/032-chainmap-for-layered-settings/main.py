from collections import ChainMap

defaults = {"theme": "light", "size": 12, "lang": "en"}
user = {"theme": "dark"}
session = {"size": 16}
settings = ChainMap(session, user, defaults)
print(dict(settings))
print(settings["theme"], settings["size"], settings["lang"])
