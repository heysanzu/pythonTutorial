nums = [34, 7, 23, 32, 5, 62]
print(sorted(nums), nums)
nums.sort(reverse=True)
print(nums)

words = ["banana", "Apple", "cherry", "date"]
print(sorted(words))
print(sorted(words, key=str.lower))
print(sorted(words, key=len))

people = [("Ana", 30), ("Raj", 22), ("Lee", 27)]
print(sorted(people, key=lambda p: p[1]))
print(list(reversed([1, 2, 3])))
