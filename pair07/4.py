def read_grades(file_name):
    grades_dict = {}
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                name, subject, grade = line.strip().split(";")
                grade = int(grade)
                if name not in grades_dict:
                    grades_dict[name] = []
                grades_dict[name].append(grade)
    return grades_dict

grades_data = read_grades("grades.csv")
student_stats = []

for name, grades in grades_data.items():
    count = len(grades)
    avg = sum(grades) / count if count > 0 else 0
    student_stats.append([avg, name, count])

student_stats.sort(key=lambda x: x[0], reverse=True)

with open("report.txt", "w", encoding="utf-8") as file:
    for avg, name, count in student_stats:
        file.write(f"{name} — оцінок: {count} — середній: {avg:.2f}\n")
    
    if student_stats:
        max_avg = student_stats[0][0]
        best_students = [item[1] for item in student_stats if item[0] == max_avg]
        
        if len(best_students) == 1:
            best_str = f"Найкращий результат: {best_students[0]} — {max_avg:.2f}"
        else:
            best_str = f"Найкращий результат: {' та '.join(best_students)} — {max_avg:.2f}"
            
        file.write(f"\n{best_str}\n")
