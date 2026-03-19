num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

product = num1 * num2
print("Multiplication result:", product)

if num2 != 0:
    quotient = num1 / num2
    print("Division result:", quotient)
else:
    print("Error: Cannot divide by zero")