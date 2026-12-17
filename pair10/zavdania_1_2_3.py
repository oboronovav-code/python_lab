#zavdania 1
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Людина: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


student1 = Student("Anna Ivanenko", "IT-10")
student2 = Student("Maksym Bondar", "IT-10")
print("--- Завдання 1 ---")
print(student1.info())
print(student2.info())

#zavdania 2
class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


people = [
    Person("Ivan Komarov"),
    Student("Anna Ivanenko", "IT-10"),
    Student("Maksym Bondar", "IT-10"),
    Teacher("Olena Kovalenko", "Python"),
]

print("\n--- Завдання 2 ---")
for person in people:
    print(person.info())

#zavdania 3
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        for existing in self.students:
            if existing.name.strip().lower() == student.name.strip().lower():
                print(f"Студента '{student.name}' уже додано до курсу.")
                return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        for student in self.students:
            if student.name.strip().lower() == name.strip().lower():
                self.students.remove(student)
                return True
        return False

    def show_students(self):
        print(f"Курс: {self.title}")
        print(f"Викладач: {self.teacher.name} ({self.teacher.subject})")
        print("Студенти:")
        if not self.students:
            print("  Список порожній.")
            return
        for idx, student in enumerate(self.students, start=1):
            print(f"  {idx}. {student.info()}")


print("\n--- Завдання 3 ---")
python_teacher = Teacher("Olena Kovalenko", "Python")
demo_course = Course("Python", python_teacher)

demo_course.add_student(Student("Anna Ivanenko", "IT-10"))
demo_course.add_student(Student("Ivan Petrenko", "IT-10"))
demo_course.add_student(Student("Olha Koval", "IT-11"))
demo_course.add_student(Student("Denys Melnyk", "IT-11"))
# Спроба додати дублікат за ПІБ:
demo_course.add_student(Student("anna ivanenko", "IT-10"))

demo_course.remove_student("Ivan Petrenko")
demo_course.show_students()
