for n in [3, 8, 12, 5]:
    if n > 10:
        print("found", n)
        break
    print("checked", n)
print("after the loop")

names = ["Ana", "Raj", "Lee", "Mia"]
for index, name in enumerate(names):
    if name == "Lee":
        print("Lee is at position", index)
        break

count = 0
while True:
    count += 1
    if count == 4:
        break
print("loop stopped at", count)
