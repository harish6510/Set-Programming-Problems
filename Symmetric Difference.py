s1 = set(map(int, input("Enter first set: ").split()))
s2 = set(map(int, input("Enter second set: ").split()))

result = s1.symmetric_difference(s2)

print("Symmetric difference:", result)
