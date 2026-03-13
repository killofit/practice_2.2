import requests

urls = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]

for url in urls:
    try:
        response = requests.get(url)

        if response.status_code == 200:
            status = "доступен"
        elif response.status_code == 403:
            status = "вход запрещен"
        elif response.status_code == 404:
            status = "не найден"
        else:
            status = f"код {response.status_code}"

        print(f"URL: {url} – {status} – {response.status_code}")

    except:
        print(f"URL: {url} – не доступен – ошибка")
