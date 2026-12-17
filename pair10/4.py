class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group, grades=None):
        super().__init__(name)
        self.group = group
        self.grades = []
        if grades:
            for grade in grades:
                self.add_grade(grade)

    def add_grade(self, grade):
        if isinstance(grade, bool) or not isinstance(grade, int):
            raise ValueError("Оцінка має бути цілим числом від 1 до 12.")
        if grade < 1 or grade > 12:
            raise ValueError("Оцінка повинна бути в межах від 1 до 12.")
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def info(self):
        grades_text = ", ".join(str(g) for g in self.grades) if self.grades else "немає оцінок"
        return (
            f"Учень: {self.name}, група: {self.group}, "
            f"оцінки: [{grades_text}], середній бал: {self.average():.2f}"
        )


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


class Course:
    def __init__(self, title, teacher, data_file="course_data.txt"):
        self.title = title
        self.teacher = teacher
        self.students = []
        self.data_file = data_file

    def add_student(self, student):
        if self.find_student(student.name) is not None:
            print(f"Студент '{student.name}' уже є у курсі.")
            return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        student = self.find_student(name)
        if student is not None:
            self.students.remove(student)
            return True
        return False

    def find_student(self, name):
        target = name.strip().lower()
        for student in self.students:
            if student.name.strip().lower() == target:
                return student
        return None

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)
        if student is None:
            print("Студента не знайдено.")
            return False
        student.add_grade(grade)
        return True

    def show_course(self):
        print(f"\nКурс: {self.title}")
        print(f"Викладач: {self.teacher.name} ({self.teacher.subject})")
        print("Студенти:")
        if not self.students:
            print("  Список студентів порожній.")
            return
        for idx, student in enumerate(self.students, start=1):
            print(f"  {idx}. {student.info()}")

    def show_rating(self):
        print("\nРейтинг:")
        if not self.students:
            print("  Немає студентів для формування рейтингу.")
            return
        ranked = sorted(self.students, key=lambda s: s.average(), reverse=True)
        for idx, student in enumerate(ranked, start=1):
            print(f"  {idx}. {student.name} — {student.average():.2f}")

    def save_to_file(self):
        try:
            with open(self.data_file, "w", encoding="utf-8") as file:
                for student in self.students:
                    grades_str = ",".join(str(g) for g in student.grades)
                    file.write(f"{student.name};{student.group};{grades_str}\n")
            print("Дані збережено.")
        except OSError as err:
            print(f"Помилка збереження файлу: {err}")

    def load_from_file(self):
        self.students = []
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                for line_num, raw_line in enumerate(file, start=1):
                    line = raw_line.strip()
                    if not line:
                        continue
                    parts = line.split(";")
                    if len(parts) != 3:
                        print(f"Попередження: некоректний формат у рядку {line_num}.")
                        continue

                    name = parts[0].strip()
                    group = parts[1].strip()
                    grades_raw = parts[2].strip()

                    if not name or not group:
                        print(f"Попередження: порожні дані у рядку {line_num}.")
                        continue

                    student = Student(name, group)
                    if grades_raw:
                        valid = True
                        for item in grades_raw.split(","):
                            item_clean = item.strip()
                            try:
                                student.add_grade(int(item_clean))
                            except ValueError as err:
                                print(
                                    f"Попередження: помилка оцінки '{item_clean}' "
                                    f"у рядку {line_num} ({err})."
                                )
                                valid = False
                                break
                        if not valid:
                            continue

                    self.add_student(student)
        except FileNotFoundError:
            print("Файл course_data.txt ще не існує. Починаємо з порожнього списку.")
        except OSError as err:
            print(f"Помилка читання файлу: {err}. Починаємо з порожнього списку.")


def main():
    teacher = Teacher("Olena Kovalenko", "Python")
    course = Course("Python", teacher, data_file="course_data.txt")
    course.load_from_file()

    while True:
        print("\n1 — показати курс")
        print("2 — додати студента")
        print("3 — виставити оцінку")
        print("4 — знайти студента")
        print("5 — рейтинг")
        print("6 — видалити студента")
        print("7 — зберегти дані")
        print("0 — вихід")

        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            course.show_course()
        elif choice == "2":
            name = input("ПІБ студента: ").strip()
            group = input("Група: ").strip()
            if not name or not group:
                print("ПІБ та група не можуть бути порожніми.")
                continue
            if course.add_student(Student(name, group)):
                print("Студента додано.")
        elif choice == "3":
            name = input("ПІБ студента: ").strip()
            grade_text = input("Оцінка (1-12): ").strip()
            try:
                grade = int(grade_text)
                if course.add_grade_to_student(name, grade):
                    print("Оцінку виставлено.")
            except ValueError as err:
                print(f"Помилка: {err}")
        elif choice == "4":
            name = input("ПІБ для пошуку: ").strip()
            student = course.find_student(name)
            if student:
                print(student.info())
            else:
                print("Студента не знайдено.")
        elif choice == "5":
            course.show_rating()
        elif choice == "6":
            name = input("ПІБ для видалення: ").strip()
            if course.remove_student(name):
                print("Студента видалено.")
            else:
                print("Студента не знайдено.")
        elif choice == "7":
            course.save_to_file()
        elif choice == "0":
            print("Вихід.")
            break
        else:
            print("Невірний пункт меню.")


if __name__ == "__main__":
    main()
