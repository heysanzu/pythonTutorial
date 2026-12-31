colours = {"red", "green", "blue", "red"}
print(sorted(colours), len(colours))
colours.add("yellow")
colours.add("red")
colours.discard("green")
print(sorted(colours))
print("blue" in colours, "pink" in colours)

print(sorted(set([3, 1, 2, 3, 1])))
print(sorted(set("mississippi")))
print(type({}).__name__, type(set()).__name__)

try:
    colours.remove("pink")
except KeyError as error:
    print("KeyError:", error)
