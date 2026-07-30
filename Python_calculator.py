# This is python calculator using if statement.

operator = input("Enter an operator (+ - * /): ")
Num1 = float(input("Enter the 1st number: "))
Num2 = float(input("Enter the 2nd number: "))

if operator == "+":
    result = Num1 + Num2
    print(f"Answer is {round(result,2)}.")
elif operator == "-":
    result = Num1 - Num2
    print(f"Answer is {round(result,2)}.")
elif operator == "*":
    result = Num1 * Num2
    print(f"Answer is {round(result,2)}.")
elif operator == "/":
    result = Num1 / Num2
    print(f"Answer is {round(result,2)}.")
else:
    print(f"{operator} is not a valid operator.")