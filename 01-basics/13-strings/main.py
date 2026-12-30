s = "  Python Programming  "

print(s.strip())
print(s.upper(), s.lower())
print(s.strip().replace("Python", "Java"))

word = "python"
print(word[0], word[-1], word[1:4], word[::-1])

csv_line = "red,green,blue"
colors = csv_line.split(",")
print(colors)
print(" | ".join(colors))

print("is palindrome:", "level" == "level"[::-1])
