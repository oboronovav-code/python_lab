try:
    a = float(input("A:"))
    b = float(input("B:"))
    operation = input("Operation (+, -, *, /): ")

    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    elif operation == "*":
        result = a * b
    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError("На нуль ділити не можна.")
        result = a / b
    else:
        raise ValueError("Помилка: невідома операція.")
    print("Результат:", result)

except ValueError as ve:
    print("Помилка:", ve)
except ZeroDivisionError as zde:
    print("Помилка:", zde)
