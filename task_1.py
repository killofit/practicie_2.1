print("Создание файла")
try:
    with open('resource/text.txt', 'w') as file:
        file.write("Врач спрашивает программиста:\n")
        file.write("— На что жалуетесь?\n")
        file.write("— Доктор, у меня глаза красные.\n")
        file.write("— Давно?\n")
        file.write("— Уже третью неделю. Я даже патчи скачал.\n")
    print("Файл создан")
except Exception as e:
    print(f"Ошибка при создании файла: {e}")
print("Результат:")
try:
    with open('resource/text.txt', 'r') as file:
        lines = file.readlines()

    clean_lines = []
    for line in lines:
        clean_lines.append(line.rstrip('\n'))

    line_count = len(clean_lines)
    print(f"Количество строк в файле: {line_count}")

    word_count = 0
    for line in clean_lines:
        words = line.split()
        word_count += len(words)
    print(f"Количество слов в файле: {word_count}")

    longest_line = ""
    max_length = 0
    for line in clean_lines:
        if len(line) > max_length:
            max_length = len(line)
            longest_line = line
    print(f"Самая длинная строка {longest_line}:")

except FileNotFoundError:
    print("Файл не найден!")
except Exception as e:
    print(f"Ошибка при чтении файла: {e}")