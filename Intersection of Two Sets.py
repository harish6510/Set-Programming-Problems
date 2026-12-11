s1 = set(map(int, input("Enter first set: ").split()))
s2 = set(map(int, input("Enter second set: ").split()))

result = s1.intersection(s2)

print("Intersection:", result)
