class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} не додається.")

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"

students = [ Student("Anna"), Student("Ivan"), Student("Olha"), Student("Maksym"), Student("Sofiia"), ]

students[0].add_grade(10)
students[0].add_grade(11)
students[0].add_grade(7)

students[1].add_grade(9)
students[1].add_grade(10)

students[2].add_grade(10)
students[2].add_grade(10)
students[2].add_grade(8)

students[3].add_grade(12)
students[3].add_grade(9)
students[3].add_grade(11)

students[4].add_grade(8)
students[4].add_grade(9)

for st in students:
  print(f"{st.name} — {st.average():.2f}")

best_avg = 0
for st in students:
  avg = st.average()
  if avg > best_avg:
    best_avg = avg

print("\nНайкращі учні:")
for st in students:
  if abs(st.average() - best_avg) < 1e-9:
    print(f"{st.name} — {st.average():.2f} (найкращий)")
