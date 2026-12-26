old = {"name": "Sam", "age": 20, "city": "Patna"}
new = {"name": "Sam", "age": 21, "email": "sam@example.com"}

added = {k: new[k] for k in new.keys() - old.keys()}
removed = {k: old[k] for k in old.keys() - new.keys()}
changed = {k: (old[k], new[k]) for k in old.keys() & new.keys() if old[k] != new[k]}

print("added:", added)
print("removed:", removed)
print("changed:", changed)
