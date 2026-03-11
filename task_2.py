print("Создание файла")
try:
    with open('resource/students.txt', 'w') as file:
        file.write("Иванов Иван:5,4,3,5\n")
        file.write("Петров Петр:4,3,4,4\n")
        file.write("Сидорова Мария:5,5,5,5\n")
    print("Файл создан")
except Exception as e:
    print(f"Ошибка при создании файла: {e}")

try:
    with open('resource/students.txt', 'r') as file:
        lines = file.readlines()

    students_names = []
    students_averages = []
    students_all_data = []

    for line in lines:
        line = line.strip()
        parts = line.split(':')
        name = parts[0]
        grades_str = parts[1]
        grades_list = grades_str.split(',')
        grades_numbers = []
        sum_grades = 0
        for grade in grades_list:
            grade_num = int(grade)
            grades_numbers.append(grade_num)
            sum_grades += grade_num

        average = sum_grades / len(grades_numbers) #средний балл

        students_names.append(name)
        students_averages.append(average)
        students_all_data.append({
            'name': name,
            'average': average,
            'grades': grades_numbers
        })

        print(f"{name}: оценки {grades_numbers}, средний балл = {average:.2f}")

    with open('resource/result.txt', 'w') as file:
        file.write("СТУДЕНТЫ СО СРЕДНИМ БАЛЛОМ ВЫШЕ 4.0:\n")

        excellent_count = 0
        for student in students_all_data:
            if student['average'] > 4.0:
                file.write(f"{student['name']}: средний балл = {student['average']:.2f}\n")
                file.write(f"Оценки: {student['grades']}\n\n")
                excellent_count += 1

        if excellent_count == 0:
            file.write("Нет студентов с баллом выше 4.0\n")

    print(f"Результаты сохранены в файл result.txt")
    print(f"Студентов с баллом выше 4.0: {excellent_count}")

    if students_all_data:
        best_average = 0
        best_student = None

        for student in students_all_data:
            if student['average'] > best_average:
                best_average = student['average']
                best_student = student

        print(f"Лучший студент: {best_student['name']}")
        print(f"Средний балл: {best_student['average']:.2f}")
        print(f"Оценки: {best_student['grades']}")

    print("Содержимое файла result.txt:")

    with open('resource/result.txt', 'r') as file:
        content = file.read()
    print(content)

except FileNotFoundError:
    print("Файл students.txt не найден!")
except Exception as e:
    print(f"Ошибка при анализе: {e}")
