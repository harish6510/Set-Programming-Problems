s = input("Enter a string: ")
result = set()

for i in s:
    result.add(i)

print("Unique characters:", result)
print("Number of unique characters:", len(result))
