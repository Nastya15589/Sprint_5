import random
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    yield driver
    driver.quit()


@pytest.fixture
def random_ad_title():
    def _random_title():
        words = [
            "Продам", "Куплю", "Сдам", "Сниму", "Обменяю",
            "Новый", "Б/у", "Отличный", "Хороший", "Красивый",
            "Срочно", "Недорого", "Качественный", "Удобный", "Стильный"
        ]

        items = [
            "телефон", "ноутбук", "планшет", "часы", "автомобиль",
            "квартиру", "дом", "велосипед", "холодильник", "диван",
            "фотоаппарат", "наушники", "телевизор", "стиральную машину"
        ]

        title = f"{random.choice(words)} {random.choice(items)}"
        return title

    return _random_title


@pytest.fixture
def random_ad_description():
    def _random_description(min_words=5, max_words=20):
        words = [
            "продам", "купим", "сдам", "сниму", "обменяю",
            "новый", "б/у", "отличное", "хорошее", "плохое",
            "качественный", "дешево", "дорого", "срочно", "недорого",
            "красивый", "удобный", "практичный", "стильный", "современный",
            "доставка", "гарантия", "самовывоз", "торг", "скидка"
        ]

        num_words = random.randint(min_words, max_words)
        description = ' '.join(random.choice(words) for _ in range(num_words)) + "."
        return description

    return _random_description


@pytest.fixture
def random_price():
    def _random_price(min_price=100, max_price=100000):
        return random.randint(min_price, max_price)

    return _random_price




