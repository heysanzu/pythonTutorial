student = {"name": "Sam", "age": 21, "marks": [80, 90]}

print(student["name"])
print(student.get("city", "unknown"))

student["city"] = "Bhagalpur"
student.update({"age": 22})
del student["marks"]

for key, value in student.items():
    print(key, "=", value)

text = "banana"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)

defaults = {"theme": "light", "size": 12}
custom = {"theme": "dark"}
print(defaults | custom)
