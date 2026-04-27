from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker

from locators import LoginPage as LP, MainPage as MP


class TestLoginPage:
    test_password = "TestPass123!"
    test_email = "test.user2027@autotest.com"
    url = 'https://qa-desk.education-services.ru/'

    def test_registration_new_user_success(self, driver, check_text, check_url, check_web_element_visible):
        driver.get(self.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.NO_ACCOUNT_BUTTON).click()
        test_email = Faker().email()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(test_email)
        test_password = Faker().password()
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.REPEAT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        expected_url = 'https://qa-desk.education-services.ru/regiatration'

        check_text(MP.PROFILE_NAME, "User.")
        assert check_web_element_visible(MP.PROFILE_NAME)
        check_url(expected_url)



    def test_invalid_mask_email_show_error_message(self, driver, check_text, check_web_element_visible):
        driver.get(self.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys('test123gmailcom')
        test_password = Faker().password()
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.REPEAT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        check_text(LP.ERROR_MESSAGE, "Ошибка")
        check_web_element_visible(LP.ERROR_INPUT_EMAIL_FIELD)
        check_web_element_visible(LP.ERROR_INPUT_PASSWORD_FIELD)
        check_web_element_visible(LP.ERROR_INPUT_REPEAT_PASSWORD_FIELD)


    def test_registration_existing_user_show_error_message(self, driver, check_web_element_visible, check_text):
        driver.get(self.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(self.test_email)
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(self.test_password)
        driver.find_element(*LP.REPEAT_PASSWORD_FIELD).send_keys(self.test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        check_text(LP.ERROR_MESSAGE, "Ошибка")
        check_web_element_visible(LP.ERROR_INPUT_EMAIL_FIELD)
        check_web_element_visible(LP.ERROR_INPUT_PASSWORD_FIELD)
        check_web_element_visible(LP.ERROR_INPUT_REPEAT_PASSWORD_FIELD)


    def test_login_user_authorization_user(self, driver, check_text, check_web_element_visible, check_url):
        driver.get(self.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(self.test_email)
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(self.test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        expected_url = 'https://qa-desk.education-services.ru/login'

        check_text(MP.PROFILE_NAME, "User.")
        check_web_element_visible(MP.AVATAR_BUTTON)
        check_url(expected_url)


    def test_logout_user_success(self, driver, check_web_element_visible, assert_element_invisible):
        driver.get(self.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(self.test_email)
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(self.test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.EXIT_BUTTON)).click()

        assert_element_invisible(MP.PROFILE_NAME)
        assert_element_invisible(MP.AVATAR_BUTTON)
        check_web_element_visible(LP.LOGIN_AND_REGISTRATION_BUTTON)




















