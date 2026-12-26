import json

class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__, sort_keys=True)

class User(JsonMixin):
    def __init__(self, name, age):
        self.name, self.age = name, age

print(User("Sam", 21).to_json())
