lines = 0
words = 0
chars = 0

str_len = -1
str_num = 0
str_text = ""

with open("text.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        lines += 1
        clean = line.strip()
        words += len(clean.split())
        chars += len(clean)
        
        if len(clean) > str_len:
            str_len = len(clean)
            str_num = number
            str_text = clean

print(f"Рядків: {lines}\nСлів: {words}\nСимволів: {chars}\nНайдовший рядок: {str_num} {str_len} символів)\nТекст рядка: {str_text}")
