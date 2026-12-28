import re

def split_camel(name):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name).split()

for name in ("camelCaseName", "parseHTTPResponse", "userID42Value"):
    print(name, split_camel(name))
