import random
import pytest
from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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
def check_text(driver):
    def _check_text(locator, expected_text, timeout=10):
        element = WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
        actual_text = element.text
        assert actual_text == expected_text
        return True
    return _check_text

@pytest.fixture
def check_web_element_visible(driver):
    def _check_visible(locator, timeout=10):
        try:
            WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
    return _check_visible

@pytest.fixture
def check_url(driver):
    def _check_url(expected_url, timeout=10):
        WebDriverWait(driver, timeout).until(EC.url_to_be(expected_url))
        current_url = driver.current_url
        assert current_url == expected_url
        return True
    return _check_url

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

@pytest.fixture
def assert_element_invisible(driver):

    def _assert_element_invisible(locator, timeout=10):

        try:
            WebDriverWait(driver, timeout).until(EC.invisibility_of_element_located(locator))
            return True

        except TimeoutException:
            return False

    return _assert_element_invisible



