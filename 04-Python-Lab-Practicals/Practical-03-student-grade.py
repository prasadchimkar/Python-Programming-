
m1 = int(input("Enter marks of course 1: "))
m2 = int(input("Enter marks of course 2: "))
m3 = int(input("Enter marks of course 3: "))
m4 = int(input("Enter marks of course 4: "))
m5 = int(input("Enter marks of course 5: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("Total Marks =", total)
print("Percentage =", percentage)

if m1 >= 40 and m2 >= 40 and m3 >= 40 and m4 >= 40 and m5 >= 40:

    print("Result: PASS")

    if percentage > 75:
        print("Grade: Distinction")
    elif percentage >= 60:
        print("Grade: First Division")
    elif percentage >= 50:
        print("Grade: Second Division")
    else:
        print("Grade: Third Division")

else:
    print("Result: FAIL")
    print("Grade: No Grade")
  
