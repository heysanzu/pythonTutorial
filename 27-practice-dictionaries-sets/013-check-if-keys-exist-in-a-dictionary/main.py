data = {"name": "Sam", "age": 21, "city": "Patna"}
print("name" in data)
print({"name", "age"} <= data.keys())
print(any(k in data for k in ("phone", "email")))
