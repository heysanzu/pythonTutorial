routes = {frozenset({"Patna", "Delhi"}): 1000, frozenset({"Delhi", "Mumbai"}): 1400}
print(routes[frozenset({"Delhi", "Patna"})])
print(routes[frozenset({"Mumbai", "Delhi"})])
