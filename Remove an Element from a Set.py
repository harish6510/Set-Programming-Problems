s = set(map(int, input("Enter numbers: ").split()))
num = int(input("Enter element to remove: "))

if num in s:
    s.remove(num)
    print("Updated set:", s)
else:
    print("Element not found")
