s1 = set(map(int, input("Enter first set: ").split()))
s2 = set(map(int, input("Enter second set: ").split()))

if s1.issuperset(s2):
    print("First set is a superset")
else:
    print("First set is not a superset")
