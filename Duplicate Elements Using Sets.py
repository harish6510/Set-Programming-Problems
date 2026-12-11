arr = list(map(int, input("Enter numbers: ").split()))
seen = set()
duplicates = set()

for i in arr:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)

print("Duplicate elements:", duplicates)
