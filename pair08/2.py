def grade_input():
    while True:
        try:
            input_grade = input("Оцінка: ").strip()
            grade = int(input_grade)
            if input_grade not in [str(i) for i in range(1, 13)]:
                raise ValueError("Оцінка повинна бути числом від 1 до 12.")
            return grade
        except ValueError as e:
            print(f"Помилка: {e}")

grade = grade_input()
print("Прийнято:", grade)
