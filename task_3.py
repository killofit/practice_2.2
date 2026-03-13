import requests
import json

currencies = {}
groups = {}

try:
    with open("save.json", 'r') as f:
        groups = json.load(f)
    print("Группы загружены из файла")
except:
    groups = {}
    print("Создан новый файл для групп")

while True:
    print("Мониторинг курсов валют")
    print("1. Загрузить данные о валютах")
    print("2. Показать все валюты")
    print("3. Найти валюту по коду")
    print("4. Создать группу валют")
    print("5. Показать все группы")
    print("6. Добавить валюту в группу")
    print("7. Удалить валюту из группы")
    print("8. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        try:
            response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
            if response.status_code == 200:
                currencies = response.json()['Valute']
                print("Данные загружены")
            else:
                print("Ошибка загрузки")
        except:
            print("Ошибка соединения")

    elif choice == "2":
        if not currencies:
            print("Сначала загрузите данные (пункт 1)")
        else:
            for code, info in currencies.items():
                print(f"{code:<5} {info['Name']:<25} {info['Value']:.2f}")

    elif choice == "3":
        if not currencies:
            print("Сначала загрузите данные")
        else:
            code = input("Введите код валюты (USD, EUR и т.д.): ").upper()
            if code in currencies:
                info = currencies[code]
                print(f"{code} - {info['Name']}")
                print(f"Курс: {info['Value']} руб.")
                print(f"Предыдущий курс: {info['Previous']} руб.")
            else:
                print("Валюта не найдена")

    elif choice == "4":
        if not currencies:
            print("Сначала загрузите данные")
        else:
            name = input("Название группы: ")
            if name and name not in groups:
                groups[name] = []
                print(f"Группа '{name}' создана")
                with open("save.json", 'w') as f:
                    json.dump(groups, f)
                print("Сохранено в файл")
            else:
                print("Такая группа уже есть")

    elif choice == "5":
        if not groups:
            print("Нет групп")
        else:
            for name, currencies_list in groups.items():
                if currencies_list:
                    print(f"{name}: {', '.join(currencies_list)}")
                else:
                    print(f"{name}: пусто")

    elif choice == "6":
        if not groups:
            print("Сначала создайте группу")
        else:
            print("Группы:", ", ".join(groups.keys()))
            group = input("Введите название группы: ")
            if group in groups:
                code = input("Код валюты: ").upper()
                if code in currencies:
                    if code not in groups[group]:
                        groups[group].append(code)

                        with open("save.json", 'w') as f:
                            json.dump(groups, f)
                        print(f"{code} добавлен в группу {group}")
                    else:
                        print("Такая валюта уже есть в группе")
                else:
                    print("Валюта не найдена")
            else:
                print("Группа не найдена")

    elif choice == "7":
        if not groups:
            print("Нет групп")
        else:
            print("Группы:", ", ".join(groups.keys()))
            group = input("Введите название группы: ")
            if group in groups and groups[group]:
                print(f"Валюты в группе: {', '.join(groups[group])}")
                code = input("Код валюты для удаления: ").upper()
                if code in groups[group]:
                    groups[group].remove(code)
                    with open("save.json", 'w') as f:
                        json.dump(groups, f)
                    print(f"{code} удален из группы")
                else:
                    print("Валюты нет в группе")
            else:
                print("Группа пуста или не найдена")

    elif choice == "8":
        break

    else:
        print("Неверный выбор")