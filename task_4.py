import requests

while True:
    print("1. Профиль пользователя")
    print("2. Репозитории пользователя")
    print("3. Поиск репозиториев")
    print("4. Выход")

    choice = input("Выберите действие (1-4): ").strip()

    if choice == '1':
        username = input("Введите имя пользователя: ").strip()
        try:
            url = f"https://api.github.com/users/{username}"
            response = requests.get(url)

            if response.status_code == 200:
                user = response.json()
                print(f"Профиль: {username}")
                print(f"Имя: {user.get('name', 'Не указано')}")
                print(f"Ссылка на профиль: {user['html_url']}")
                print(f"Количество репозиториев: {user['public_repos']}")
                print(f"Количество подписчиков: {user['followers']}")
                print(f"Количество подписок: {user['following']}")
            else:
                print(f"{username} не найден")
        except:
            print("Ошибка соединения")

    elif choice == '2':
        username = input("Введите имя пользователя: ").strip()
        try:
            url = f"https://api.github.com/users/{username}/repos"
            response = requests.get(url)

            if response.status_code == 200:
                repos = response.json()
                print(f"Найдено репозиториев: {len(repos)}")

                for repo in repos:
                    print(f"Название: {repo['name']}")
                    print(f"Ссылка: {repo['html_url']}")
                    print(f"Язык: {repo.get('language', 'Не указан')}")
                    print(f"Видимость: {'Приватный' if repo['private'] else 'Публичный'}")
                    print(f"Ветка по умолчанию: {repo['default_branch']}")
            else:
                print(f"{username} не найден")
        except:
            print("Ошибка соединения")

    elif choice == '3':
        query = input("Введите название для поиска: ").strip()
        try:
            url = f"https://api.github.com/search/repositories?q={query}"
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()
                repos = data.get('items', [])

                print(f"Найдено репозиториев: {len(repos)}")

                for repo in repos[:5]:
                    print(f"Название: {repo['name']}")
                    print(f"Владелец: {repo['owner']['login']}")
                    print(f"Ссылка: {repo['html_url']}")
                    print(f"Язык: {repo.get('language', 'Не указан')}")
            else:
                print("Ошибка поиска")
        except:
            print("Ошибка соединения")

    elif choice == '4':
        break

    else:
        print("Неверный выбор")