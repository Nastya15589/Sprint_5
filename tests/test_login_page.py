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
        driver.find_element(*LP.login_and_registration_button).click()
        driver.find_element(*LP.no_account_button).click()
        test_email = Faker().email()
        driver.find_element(*LP.input_email_field).send_keys(test_email)
        test_password = Faker().password()
        driver.find_element(*LP.input_password_field).send_keys(test_password)
        driver.find_element(*LP.repeat_password_field).send_keys(test_password)
        driver.find_element(*LP.create_account_button).click()

        expected_url = 'https://qa-desk.education-services.ru/regiatration'

        check_text(MP.profile_name, "User.")
        assert check_web_element_visible(MP.profile_name)
        check_url(expected_url)



    def test_invalid_mask_email_show_error_message(self, driver, check_text, check_web_element_visible):
        driver.get(self.url)
        driver.find_element(*LP.login_and_registration_button).click()
        driver.find_element(*LP.no_account_button).click()
        driver.find_element(*LP.input_email_field).send_keys('test123gmailcom')
        test_password = Faker().password()
        driver.find_element(*LP.input_password_field).send_keys(test_password)
        driver.find_element(*LP.repeat_password_field).send_keys(test_password)
        driver.find_element(*LP.create_account_button).click()

        check_text(LP.error_message, "Ошибка")
        check_web_element_visible(LP.error_input_email_field)
        check_web_element_visible(LP.error_input_password_field)
        check_web_element_visible(LP.error_input_repeat_password_field)


    def test_registration_existing_user_show_error_message(self, driver, check_web_element_visible, check_text):
        driver.get(self.url)
        driver.find_element(*LP.login_and_registration_button).click()
        driver.find_element(*LP.no_account_button).click()
        driver.find_element(*LP.input_email_field).send_keys(self.test_email)
        driver.find_element(*LP.input_password_field).send_keys(self.test_password)
        driver.find_element(*LP.repeat_password_field).send_keys(self.test_password)
        driver.find_element(*LP.create_account_button).click()

        check_text(LP.error_message, "Ошибка")
        check_web_element_visible(LP.error_input_email_field)
        check_web_element_visible(LP.error_input_password_field)
        check_web_element_visible(LP.error_input_repeat_password_field)


    def test_login_user_authorization_user(self, driver, check_text, check_web_element_visible, check_url):
        driver.get(self.url)
        driver.find_element(*LP.login_and_registration_button).click()
        driver.find_element(*LP.input_email_field).send_keys(self.test_email)
        driver.find_element(*LP.input_password_field).send_keys(self.test_password)
        driver.find_element(*LP.create_account_button).click()

        expected_url = 'https://qa-desk.education-services.ru/login'

        check_text(MP.profile_name, "User.")
        check_web_element_visible(MP.avatar_button)
        check_url(expected_url)


    def test_logout_user_success(self, driver, check_web_element_visible, assert_element_invisible):
        driver.get(self.url)
        driver.find_element(*LP.login_and_registration_button).click()
        driver.find_element(*LP.input_email_field).send_keys(self.test_email)
        driver.find_element(*LP.input_password_field).send_keys(self.test_password)
        driver.find_element(*LP.create_account_button).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.exit_button)).click()

        assert_element_invisible(MP.profile_name)
        assert_element_invisible(MP.avatar_button)
        check_web_element_visible(LP.login_and_registration_button)




















