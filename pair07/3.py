students = []
with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            name, score = line.strip().split(";")
            students.append([name, int(score)])

students1 = [i for i in students if i[1] > 80]
students1.sort(key=lambda student: student[1], reverse=True)

with open("result.txt", "w", encoding="utf-8") as file:
    for name, score in students1:
        print(f"{name};{score}", file=file)
