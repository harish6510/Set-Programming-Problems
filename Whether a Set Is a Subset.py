s1 = set(map(int, input("Enter first set: ").split()))
s2 = set(map(int, input("Enter second set: ").split()))

if s1.issubset(s2):
    print("First set is a subset")
else:
    print("First set is not a subset")
