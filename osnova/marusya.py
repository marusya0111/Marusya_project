import requests
import random

from bs4 import BeautifulSoup

MONTHS_RU = {
    1: "января",
    2: "февраля",
    3: "марта",
    4: "апреля",
    5: "мая",
    6: "июня",
    7: "июля",
    8: "августа",
    9: "сентября",
    10: "октября",
    11: "ноября",
    12: "декабря",
}


HEADERS = {
    "User-Agent": "WikiFactBot/1.0 (your_email@example.com)"
}


def get_wiki_fact_by_date(date_str: str) -> str | None:
    day, month = map(int, date_str.split(".")[:2]) #Подгоняем под нужный формат дату

    page_title = f"{day}_{MONTHS_RU[month]}" #фактически заголовок для страницы сверху есть нумерация

    url = "https://ru.wikipedia.org/w/api.php" #++api ссылка к wiki (желательно вынеси в .env).сделано+
    params = {
        "action": "parse",
        "page": page_title,
        "prop": "text",
        "format": "json",
    }
    response = requests.get(url, params=params, headers=HEADERS, timeout=10) #делаем запрос на вики
    data = response.json()

    if "error" in data: #типо если ошибка вернется None можно проверить будет
        return None

    html = data["parse"]["text"]["*"]
    #Новая штука для тебя позволяет преобразовать текст в набор html тегов и по ним навигация
    soup = BeautifulSoup(html, "html.parser")

    facts = []
    #вот как раз навигация ищем все теги li там на странице есть html теги и можем заметить что под <li> записаны факты
    for li in soup.find_all("li"):
        text = li.get_text()

        if "—" in text and any(char.isdigit() for char in text[:6]):
            facts.append(text.strip())
    #После того как сформировали список мы случайный факт выбираем
    return random.choice(facts)


# пример
print(get_wiki_fact_by_date("01.01"))