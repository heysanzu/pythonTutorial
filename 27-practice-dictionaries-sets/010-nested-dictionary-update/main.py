config = {"server": {"port": 8000, "debug": False}, "db": {"name": "app"}}
config["server"]["debug"] = True
config.setdefault("cache", {})["ttl"] = 60
print(config)
