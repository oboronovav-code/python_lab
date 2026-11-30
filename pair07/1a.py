fragment = input("Введіть фрагмент тексту для пошуку: ").lower()
found = 0

with open("text.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        clean = line.strip()
        if fragment in clean.lower():
            print(f"{number}: {clean}")
            found += 1

if found == 0:
    print("Збігів немає.")