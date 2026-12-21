import json

raw = '{"name":"Sam","skills":["python","sql"],"address":{"city":"Patna","pin":"800001"},"active":true}'

data = json.loads(raw)
print(json.dumps(data, indent=2, sort_keys=True))
print(type(data["active"]).__name__, data["skills"][0])

try:
    json.loads("{bad json}")
except json.JSONDecodeError as error:
    print("Invalid JSON:", error.msg)
