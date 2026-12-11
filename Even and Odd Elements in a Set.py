s = set(map(int, input("Enter numbers: ").split()))
even = set()
odd = set()

for i in s:
    if i % 2 == 0:
        even.add(i)
    else:
        odd.add(i)

print("Even elements:", even)
print("Odd elements:", odd)
