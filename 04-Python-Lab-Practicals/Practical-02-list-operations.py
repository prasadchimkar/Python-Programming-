n = int(input("Enter how many numbers: "))

numbers = []

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / n)
