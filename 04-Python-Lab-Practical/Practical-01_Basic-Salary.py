basic_pay = float(input("Enter Basic Pay: "))

DA = basic_pay * 80 / 100
HRA = basic_pay * 10 / 100
TA = basic_pay * 5 / 100

gross_salary = basic_pay + DA + HRA + TA

professional_tax = gross_salary * 2 / 100

net_salary = gross_salary - professional_tax

print("Basic Pay:", basic_pay)
print("DA:", DA)
print("HRA:", HRA)
print("TA:", TA)
print("Gross Salary:", gross_salary)
print("Professional Tax:", professional_tax)
print("Net Salary Payable:", net_salary)
