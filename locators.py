from selenium.webdriver.common.by import By


class LoginPage:
    LOGIN_AND_REGISTRATION_BUTTON = (By.XPATH, ".//button[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Нет аккаунта']")
    INPUT_EMAIL_FIELD = (By.XPATH, ".//div[@class='input_inputDefault__UmPK0']/input[@placeholder='Введите Email']")
    INPUT_PASSWORD_FIELD = (By.XPATH, ".//div[@class='input_inputDefault__UmPK0']/input[@placeholder='Пароль']")
    REPEAT_PASSWORD_FIELD = (By.XPATH, ".//div[@class='input_inputDefault__UmPK0']/input[@placeholder='Повторите пароль']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "(.//button[@type='submit'])[2]")
    ERROR_INPUT_EMAIL_FIELD = (By.XPATH, ".//div[@class='input_inputError__fLUP9'][1]/input[@placeholder='Введите Email']")
    ERROR_INPUT_PASSWORD_FIELD = (By.XPATH, ".//div[@class='input_inputError__fLUP9']/input[@placeholder='Пароль']")
    ERROR_INPUT_REPEAT_PASSWORD_FIELD = (By.XPATH, ".//div[@class='input_inputError__fLUP9']/input[@placeholder='Повторите пароль']")
    ERROR_MESSAGE = (By.XPATH, ".//span[text()='Ошибка']")


class MainPage:
    AVATAR_BUTTON = (By.XPATH, ".//button[@class='circleSmall']")
    PROFILE_NAME = (By.XPATH, ".//h3[@class='profileText name']")
    EXIT_BUTTON = (By.XPATH, ".//button[text()='Выйти']")
    CREATE_ANNOUNCEMENT_BUTTON = (By.XPATH, ".//button[text()='Разместить объявление']")
    MESSAGE_UNAUTHORIZED_USER = (By.XPATH, ".//h1[text()='Чтобы разместить объявление, авторизуйтесь']")


class CreateAnnouncementPage:
    NAME = (By.XPATH, ".//input[@placeholder='Название']")
    PRODUCT_DESCRIPTION = (By.XPATH, ".//textarea[@placeholder='Описание товара']")
    PRICE = (By.XPATH, ".//input[@placeholder='Стоимость']")
    PUBLISH_BUTTON = (By.XPATH, ".//button[text()='Опубликовать']")
    CITIES_DROPDOWN = (By.XPATH, ".//div[@class='dropDownMenu_options__CmHmm']//span")
    CATEGORY_DROPDOWN = (By.XPATH, ".//div[@class='dropDownMenu_options__CmHmm']//span")
    RADIOBUTTON_BU = (By.XPATH, "(.//div[contains(@class, 'radioUnput_input')])[2]")
    DOWN_ARROW_CATEGORY = (By.XPATH, "(.//div[@class='dropDownMenu_input__itKtw']/button[@type='button'])[1]")
    DOWN_ARROW_CITY = (By.XPATH, "(.//div[@class='dropDownMenu_input__itKtw']/button[@type='button'])[2]")


class ProfilePage:
    ADS_GALLERY = (By.XPATH, ".//div[@class='profilePage_gridAndPaginaton__togPs']")
    TITLE_ANNOUNCEMENT = (By.XPATH, ".//div[@class='card']//div[@class='about']//h2")
    PAGINATION = (By.XPATH, ".//p[@class='spanGlobal']")
    ARROW_BUTTON_RIGHT = (By.XPATH, ".//button[@class='arrowButton arrowButton--right undefined']")
