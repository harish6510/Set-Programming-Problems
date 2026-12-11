s1 = set(map(int, input("Enter first set: ").split()))
s2 = set(map(int, input("Enter second set: ").split()))

if s1.isdisjoint(s2):
    print("Disjoint sets")
else:
    print("Not disjoint sets")
