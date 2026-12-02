students = ["Ярослав", "Діна", "Данило", "Владислав", "Назар", "Петро", "Антоніна", "Мирослав", "Кіра", "Кирил"]
grades = {"Математика": 10, "Історія": 9, "Фізика": 11, "Хімія": 8, "Біологія": 10, "Географія": 9, "Література": 10, "Музика": 11, "Фізкультура": 12, "Іноземна мова": 9}

try:
    choice = int(input("1 - учень, 2 - предмет: "))
    
    if choice == 1:
        try:
            index = int(input("Індекс: "))
            print("Учень:", students[index])
        except ValueError:
            print("Помилка: індекс має бути цілим числом.")
        except IndexError:
            print("Помилка: учня з таким індексом немає.")
            
    elif choice == 2:
        subject = input("Предмет: ").strip()
        try:
            print("Оцінка:", grades[subject])
        except KeyError:
            print(f"Помилка: предмета {subject} немає.")
            
    else:
        print("Помилка: невідомий пункт меню.")
        
except ValueError:
    print("Помилка: вибір меню має бути цілим числом.")
