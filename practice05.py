#Q5
try:
    # ValueError
    num = int("abc")

except ValueError:
    print("ValueError occurred")

try:
    # TypeError
    result = "10" + 5

except TypeError:
    print("TypeError occurred")

try:
    # KeyError
    data = {"name": "Sam"}
    print(data["age"])

except KeyError:
    print("KeyError occurred")

try:
    # IndexError
    numbers = [1, 2, 3]
    print(numbers[10])

except IndexError:
    print("IndexError occurred")

try:
    # ZeroDivisionError
    print(10 / 0)

except ZeroDivisionError:
    print("ZeroDivisionError occurred")