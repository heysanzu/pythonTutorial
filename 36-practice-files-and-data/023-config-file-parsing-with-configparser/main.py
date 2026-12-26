import configparser

text = "[database]\nhost = localhost\nport = 5432\n\n[app]\ndebug = true\n"
config = configparser.ConfigParser()
config.read_string(text)
print(config["database"]["host"], config.getint("database", "port"), config.getboolean("app", "debug"))
