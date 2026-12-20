numbers = [10, 20, 30, 40, 50]

search = int(input("Enter the element to search: "))

found = False

for num in numbers:
    if num == search:
        found = True
        break

if found:
    print("Element is present in the list.")
else:
    print("Element is not present in the list.")
