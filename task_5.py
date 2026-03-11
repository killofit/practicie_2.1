import json

def write_to_log(action, book_info):
    try:
        log_entry = f"{action}: {book_info}\n"

        with open('resource/library.log', 'a') as file:
            file.write(log_entry)
    except Exception as e:
        print(f"Ошибка при записи в лог: {e}")


def clear_log_file():
    print("Очистка лог-файла")
    try:
        with open('resource/library.log', 'w') as file:
            file.write("")
        print("лог-файл очищен")

        with open('resource/library.log', 'a') as file:
            file.write("Лог-файл был очищен\n")
    except Exception as e:
            print(f"Ошибка при очистке лога: {e}")


def show_last_log_operations():
    print("Последние операции в логе:")
    try:
        with open('resource/library.log', 'r') as file:
            lines = file.readlines()

        if lines:
            start = max(0, len(lines) - 10)
            for i in range(start, len(lines)):
                print(lines[i].strip())
        else:
            print("Лог-файл пуст")
    except FileNotFoundError:
        print("Лог-файл еще не создан")
    except Exception as e:
        print(f"Ошибка при чтении лога: {e}")

books = []

try:
    with open('resource/library.json', 'r') as file:
        books = json.load(file)
    print(f"Загружено {len(books)} книг из файла")
    write_to_log("ЗАГРУЗКА", f"Загружено {len(books)} книг")
except FileNotFoundError:
    print("Создаем начальные данные библиотеки")
    books = [
        {
            "id": 1,
            "title": "Мастер и Маргарита",
            "author": "Булгаков",
            "year": 1967,
            "available": True
        },
        {
            "id": 2,
            "title": "Преступление и наказание",
            "author": "Достоевский",
            "year": 1866,
            "available": False
        }
    ]
    with open('resource/library.json', 'w') as file:
        json.dump(books, file, ensure_ascii=False, indent=2)
    write_to_log("СОЗДАНИЕ", "Созданы начальные данные библиотеки")
except Exception as e:
    print(f"Ошибка при загрузке файла: {e}")

while True:
    print("Меню:")
    print("1. Просмотр всех книг")
    print("2. Поиск по автору/названию")
    print("3. Добавление новой книги")
    print("4. Изменение статуса доступности")
    print("5. Удаление книги по ID")
    print("6. Экспорт доступных книг в файл")
    print("7. Показать последние операции (лог)")
    print("8. Очистить лог-файл")
    print("0. Выход")
    choice = input("Выберите действие (0-8): ").strip()

    if choice == '1':
        print("Все книги в библиотеке:")

        if not books:
            print("Библиотека пуста")
        else:
            for book in books:
                if book['available']:
                    status = "Доступна"
                else:
                    status = "Взята"
                print(f"ID: {book['id']}")
                print(f"   Название: {book['title']}")
                print(f"   Автор: {book['author']}")
                print(f"   Год: {book['year']}")
                print(f"   Статус: {status}")
            write_to_log("ПРОСМОТР", f"Просмотрено {len(books)} книг")

    elif choice == '2':
        print("Поиск")
        search_term = input("Введите автора или название для поиска: ").lower().strip()

        if search_term:
            found_books = []
            for book in books:
                if search_term in book['title'].lower() or search_term in book['author'].lower():
                    found_books.append(book)

            if found_books:
                print(f"Найдено книг: {len(found_books)}")
                for book in found_books:
                    if book['available']:
                        status = "ЕСТЬ"
                    else:
                        status = "НЕТУ"
                    print(f"{status} ID:{book['id']} - {book['title']} ({book['author']}, {book['year']})")
                write_to_log("ПОИСК", f"Найдено {len(found_books)} книг по запросу '{search_term}'")
            else:
                print("Книги не найдены")
                write_to_log("ПОИСК", f"Ничего не найдено по запросу '{search_term}'")
        else:
            print("Поисковый запрос не может быть пустым")

    elif choice == '3':
        print("Добавление новой книги")
        max_id = 0
        for book in books:
            if book['id'] > max_id:
                max_id = book['id']

        title = input("Введите название книги: ").strip()
        if title:
            author = input("Введите автора: ").strip()
            if author:
                try:
                    year = int(input("Введите год издания: "))

                    new_book = {
                        "id": max_id + 1,
                        "title": title,
                        "author": author,
                        "year": year,
                        "available": True
                    }

                    books.append(new_book)

                    with open('resource/library.json', 'w') as file:
                        json.dump(books, file, ensure_ascii=False, indent=2)

                    print(f"Книга '{title}' успешно добавлена с ID {new_book['id']}")
                    write_to_log("ДОБАВЛЕНИЕ", f"Добавлена книга: {title} (ID: {new_book['id']})")

                except ValueError:
                    print("Год должен быть числом")
            else:
                print("Автор не может быть пустым")
        else:
            print("Название не может быть пустым")

    elif choice == '4':
        print("Изменение статуса книги")

        try:
            book_id = int(input("Введите ID книги: "))

            found_book = None
            for book in books:
                if book['id'] == book_id:
                    found_book = book
                    break

            if found_book:
                old_status = "доступна" if found_book['available'] else "взята"
                print(f"Книга: '{found_book['title']}'")
                print(f"Текущий статус: {old_status}")

                choice2 = input("Изменить статус? (да/нет): ").lower()
                if choice2 == 'да':
                    found_book['available'] = not found_book['available']
                    new_status = "доступна" if found_book['available'] else "взята"

                    with open('resource/library.json', 'w') as file:
                        json.dump(books, file, ensure_ascii=False, indent=2)

                    print(f"Статус изменен на: {new_status}")
                    write_to_log("ИЗМЕНЕНИЕ СТАТУСА",
                                 f"Книга '{found_book['title']}' (ID: {book_id}): {old_status} -> {new_status}")
            else:
                print(f"Книга с ID {book_id} не найдена")
                write_to_log("ИЗМЕНЕНИЕ СТАТУСА", f"Попытка изменить несуществующую книгу ID: {book_id}")

        except ValueError:
            print("ID должен быть числом")

    elif choice == '5':
        print("Удаление книги")

        try:
            book_id = int(input("Введите ID книги для удаления: "))

            book_to_delete = None
            for book in books:
                if book['id'] == book_id:
                    book_to_delete = book
                    break

            if book_to_delete:
                print(f"Книга для удаления: '{book_to_delete['title']}'")
                title = book_to_delete['title']
                books.remove(book_to_delete)

                with open('resource/library.json', 'w') as file:
                    json.dump(books, file, ensure_ascii=False, indent=2)

                print("Книга удалена")
                write_to_log("УДАЛЕНИЕ", f"Удалена книга: {title} (ID: {book_id})")
            else:
                print(f"Книга с ID {book_id} не найдена")
                write_to_log("УДАЛЕНИЕ", f"Попытка удалить несуществующую книгу: {book_id}")

        except ValueError:
            print("ID должен быть числом")

    elif choice == '6':
        print("Экспорт доступных книг")

        available_books = []
        for book in books:
            if book['available']:
                available_books.append(book)

        if not available_books:
            print("Нет доступных книг для экспорта")
            write_to_log("ЭКСПОРТ", "Попытка экспорта: нет доступных книг")
        else:
            try:
                export_filename = 'resource/available_books.txt'
                with open(export_filename, 'w') as file:
                    file.write("Список доступных книг\n")

                    for book in available_books:
                        file.write(f"ID: {book['id']}\n")
                        file.write(f"Название: {book['title']}\n")
                        file.write(f"Автор: {book['author']}\n")
                        file.write(f"Год: {book['year']}\n")

                print(f"Экспортировано {len(available_books)} книг в файл {export_filename}")
                write_to_log("ЭКСПОРТ", f"Экспортировано {len(available_books)} доступных книг")

                print("Содержимое файла:")
                with open(export_filename, 'r') as file:
                    print(file.read())

            except Exception as e:
                print(f"Ошибка при экспорте: {e}")
                write_to_log("ЭКСПОРТ", f"Ошибка при экспорте: {e}")

    elif choice == '7':
        show_last_log_operations()

    elif choice == '8':
        clear_log_file()

    elif choice == '0':
        break

    else:
        print("Неверный выбор. Пожалуйста, выберите 0-8.")