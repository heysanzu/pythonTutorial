from typing import Callable, TypedDict

class User(TypedDict):
    name: str
    age: int

def average(values: list[float]) -> float:
    return sum(values) / len(values)

def find_user(users: list[User], name: str) -> User | None:
    for user in users:
        if user["name"] == name:
            return user
    return None

def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)

users: list[User] = [{"name": "Sam", "age": 21}]
print(average([1.5, 2.5, 3.5]))
print(find_user(users, "Sam"))
print(apply(lambda n: n * 10, 4))
