USERS = {"sam": "py123"}

def login(attempts_list):
    attempts = 0
    while attempts < 3:
        username, password = attempts_list[attempts]
        if USERS.get(username) == password:
            return "Login successful"
        attempts += 1
    return "Account locked"

print(login([("sam", "wrong"), ("sam", "nope"), ("sam", "py123")]))
print(login([("sam", "a"), ("sam", "b"), ("sam", "c")]))
