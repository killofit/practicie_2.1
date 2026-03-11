import csv
try:
    with open('resource/products.csv', 'w') as file:
        writer = csv.writer(file)
        writer.writerow(['Название', 'Цена', 'Количество'])
        writer.writerow(['Яблоки', 100, 50])
        writer.writerow(['Бананы', 80, 30])
        writer.writerow(['Молоко', 120, 20])
        writer.writerow(['Хлеб', 40, 100])
    print("Файл products.csv успешно создан!")
except Exception as e:
    print(f"Ошибка при создании файла: {e}")


def read_products():
    products = []
    try:
        with open('resource/products.csv', 'r') as file:
            reader = csv.reader(file)
            first_row = True
            for row in reader:
                if first_row:
                    first_row = False
                    continue
                if row:
                    products.append({
                        'name': row[0],
                        'price': int(row[1]),
                        'quantity': int(row[2])
                    })
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
    return products


def save_products(products):
    try:
        with open('resource/products.csv', 'w') as file:
            writer = csv.writer(file)
            writer.writerow(['Название', 'Цена', 'Количество'])
            for product in products:
                writer.writerow([product['name'], product['price'], product['quantity']])
        print("Данные сохранены")
    except Exception as e:
        print(f"Ошибка при сохранении: {e}")


def show_products(products):
    print("Товары:")
    print(f"{'№':<3} {'Название':<15} {'Цена':<10} {'Количество':<12} {'Стоимость':<10}")

    total_value = 0
    i = 1
    for product in products:
        value = product['price'] * product['quantity']
        total_value += value
        print(f"{i:<3} {product['name']:<15} {product['price']:<10} {product['quantity']:<12} {value:<10}")
        i = i + 1
    print(f"{'Итого:':<30} {total_value:<10}")
    return total_value


while True:
    print("Меню:")
    print("1. Показать все товары")
    print("2. Добавить новый товар")
    print("3. Поиск товара по названию")
    print("4. Расчет общей стоимости всех товаров")
    print("5. Выход")

    choice = input("Выберите действие (1-5): ").strip()

    products = read_products()

    if choice == '1':
        if products:
            show_products(products)
        else:
            print("Список товаров пуст")

    elif choice == '2':
        print("Добавление товара:")

        name = input("Введите название товара: ").strip()
        if not name:
            print("Название не может быть пустым")
            continue

        try:
            price = int(input("Введите цену товара: "))
            if price <= 0:
                print("Цена должна быть положительной")
                continue

            quantity = int(input("Введите количество: "))
            if quantity <= 0:
                print("Количество должно быть положительным")
                continue

            products.append({
                'name': name,
                'price': price,
                'quantity': quantity
            })

            save_products(products)
            print(f"Товар '{name}' добавлен")

        except ValueError:
            print("Цена и количество должны быть числами")

    elif choice == '3':
        print("Поиск")

        search = input("Введите название товара для поиска: ").strip().lower()
        if not search:
            print("Поисковый запрос не может быть пустым")
            continue

        found = []
        for product in products:
            if search in product['name'].lower():
                found.append(product)

        if found:
            print(f"Найдено товаров: {len(found)}")
            for product in found:
                value = product['price'] * product['quantity']
                print(f" {product['name']}")
                print(f"Цена: {product['price']} руб.")
                print(f"Количество: {product['quantity']} шт.")
                print(f"Общая стоимость: {value} руб.")
        else:
            print("Товары не найдены")

    elif choice == '4':
        print("Расчет общей стоимости")

        if not products:
            print("Список товаров пуст")
            continue

        total_value = 0
        print("Детальный расчет:")

        for product in products:
            value = product['price'] * product['quantity']
            total_value += value
            print(f"{product['name']}: {product['price']} руб. × {product['quantity']} шт. = {value} руб.")

        print(f"Итоговая стоимость товаров: {total_value} руб.")

        try:
            with open('resource/total_cost.txt', 'w') as file:
                file.write("Расчет общей стоимости товаров")

                for product in products:
                    value = product['price'] * product['quantity']
                    file.write(
                        f"{product['name']}: {product['price']} руб. × {product['quantity']} шт. = {value} руб.\n")

                file.write(f"Итого: {total_value} руб.\n")

            print("Расчет сохранен в файл")
        except Exception as e:
            print(f"Ошибка при сохранении: {e}")

    elif choice == '5':
        break

    else:
        print("Неверный выбор. Выберите 1-5.")
