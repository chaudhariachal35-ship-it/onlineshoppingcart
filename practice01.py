
#Q1
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    operator = input("Enter operator (+, -, *, /): ")

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    else:
        raise ValueError("Invalid Operator")

except ValueError as e:
    print("Error:", e)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")

else:
    print("Result =", result)

finally:
    print("Operation is successfully performed")






