from selenium.webdriver.common.by import By


class LoginPage:
    login_and_registration_button = (By.XPATH, ".//button[text()='Вход и регистрация']")
    no_account_button = (By.XPATH, ".//button[text()='Нет аккаунта']")
    input_email_field = (By.XPATH, ".//div[@class='input_inputDefault__UmPK0']/input[@placeholder='Введите Email']")
    input_password_field = (By.XPATH, ".//div[@class='input_inputDefault__UmPK0']/input[@placeholder='Пароль']")
    repeat_password_field = (By.XPATH, ".//div[@class='input_inputDefault__UmPK0']/input[@placeholder='Повторите пароль']")
    create_account_button = (By.XPATH, "(.//button[@type='submit'])[2]")
    error_input_email_field = (By.XPATH, ".//div[@class='input_inputError__fLUP9'][1]/input[@placeholder='Введите Email']")
    error_input_password_field = (By.XPATH, ".//div[@class='input_inputError__fLUP9']/input[@placeholder='Пароль']")
    error_input_repeat_password_field = (By.XPATH, ".//div[@class='input_inputError__fLUP9']/input[@placeholder='Повторите пароль']")
    error_message = (By.XPATH, ".//span[text()='Ошибка']")


class MainPage:
    avatar_button = (By.XPATH, ".//button[@class='circleSmall']")
    profile_name = (By.XPATH, ".//h3[@class='profileText name']")
    exit_button = (By.XPATH, ".//button[text()='Выйти']")
    create_announcement_button = (By.XPATH, ".//button[text()='Разместить объявление']")
    message_unauthorized_user = (By.XPATH, ".//h1[text()='Чтобы разместить объявление, авторизуйтесь']")


class CreateAnnouncementPage:
    name = (By.XPATH, ".//input[@placeholder='Название']")
    product_description = (By.XPATH, ".//textarea[@placeholder='Описание товара']")
    price = (By.XPATH, ".//input[@placeholder='Стоимость']")
    publish_button = (By.XPATH, ".//button[text()='Опубликовать']")
    cities_dropdown = (By.XPATH, ".//div[@class='dropDownMenu_options__CmHmm']//span")
    category_dropdown = (By.XPATH, ".//div[@class='dropDownMenu_options__CmHmm']//span")
    radiobutton_bu = (By.XPATH, "(.//div[contains(@class, 'radioUnput_input')])[2]")
    down_arrow_category = (By.XPATH, "(.//div[@class='dropDownMenu_input__itKtw']/button[@type='button'])[1]")
    down_arrow_city = (By.XPATH, "(.//div[@class='dropDownMenu_input__itKtw']/button[@type='button'])[2]")


class ProfilePage:
    ads_gallery = (By.XPATH, ".//div[@class='profilePage_gridAndPaginaton__togPs']")
    title_announcement = (By.XPATH, ".//div[@class='card']//div[@class='about']//h2")
    pagination = (By.XPATH, ".//p[@class='spanGlobal']")
    arrow_button_right = (By.XPATH, ".//button[@class='arrowButton arrowButton--right undefined']")
