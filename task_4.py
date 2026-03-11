from datetime import datetime

print("Последние 5 операций из истории:")
try:
    with open('resource/calculator.log', 'r') as file:
        lines = file.readlines()

    if lines:
        start = 0
        if len(lines) > 5:
            start = len(lines) - 5
        for i in range(start, len(lines)):
            print(lines[i].strip())
    else:
        print("Файл пуст")
except FileNotFoundError:
    print("Файл еще не создан")
except Exception as e:
    print(f"Ошибка: {e}")

print()

while True:
    print("Меню: ")
    print("Операции: +, -, *, /")
    print("Для выхода введите '0'")

    num1_input = input("Введите первое число: ").strip()
    if num1_input == '0':
        break

    num2_input = input("Введите второе число: ").strip()
    if num2_input == '0':
        break

    try:
        num1 = int(num1_input)
        num2 = int(num2_input)
    except ValueError:
        print("Ошибка: введите корректные целые числа")
        continue

    operation = input("Введите операцию (+, -, *, /): ").strip()
    if operation == '0':
        break

    result = None

    if operation == '+':
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operation == '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif operation == '*':
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif operation == '/':
        if num2 == 0:
            print("Ошибка: деление на ноль")
            continue
        else:
            result = num1 / num2
            if result.is_integer():
                result = int(result)
            print(f"{num1} / {num2} = {result}")
    else:
        print("Ошибка: выберите операцию (+, -, *, /)")
        continue

    try:
        now = datetime.now()
        time_str = now.strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{time_str}] {num1} {operation} {num2} = {result}\n"

        import os

        os.makedirs('resource', exist_ok=True)

        with open('resource/calculator.log', 'a') as file:
            file.write(log_entry)
        print("Операция записана в лог")
    except Exception as e:
        print(f"Ошибка при записи: {e}")

    print("\nПоследние 5 операций:")
    try:
        with open('resource/calculator.log', 'r') as file:
            lines = file.readlines()
        if lines:
            start = 0
            if len(lines) > 5:
                start = len(lines) - 5
            for i in range(start, len(lines)):
                print(lines[i].strip())
        else:
            print("Файл пуст")
    except FileNotFoundError:
        print("Файл еще не создан")
    except Exception as e:
        print(f"Ошибка при чтении: {e}")

    print()