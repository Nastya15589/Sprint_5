from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker

from locators import LoginPage as LP, MainPage as MP
import data as d


class TestLoginPage:

    def test_registration_new_user_success(self, driver):
        driver.get(d.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.NO_ACCOUNT_BUTTON).click()
        test_email = Faker().email()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(test_email)
        test_password = Faker().password()
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.REPEAT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.PROFILE_NAME)).text == "User."
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.PROFILE_NAME))

        WebDriverWait(driver, 10).until(EC.url_to_be(d.expected_url_registration))
        assert driver.current_url == d.expected_url_registration



    def test_invalid_mask_email_show_error_message(self, driver):
        driver.get(d.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(d.invalid_mask_email)
        test_password = Faker().password()
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.REPEAT_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_MESSAGE)).text == "Ошибка"
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_INPUT_EMAIL_FIELD))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_INPUT_PASSWORD_FIELD))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_INPUT_REPEAT_PASSWORD_FIELD))


    def test_registration_existing_user_show_error_message(self, driver):
        driver.get(d.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(d.test_email)
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(d.test_password)
        driver.find_element(*LP.REPEAT_PASSWORD_FIELD).send_keys(d.test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_MESSAGE)).text == "Ошибка"
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_INPUT_EMAIL_FIELD))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_INPUT_PASSWORD_FIELD))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.ERROR_INPUT_REPEAT_PASSWORD_FIELD))


    def test_login_user_authorization_user(self, driver):
        driver.get(d.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(d.test_email)
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(d.test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.PROFILE_NAME)).text == "User."
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.AVATAR_BUTTON))

        WebDriverWait(driver, 10).until(EC.url_to_be(d.expected_url_login))
        assert driver.current_url == d.expected_url_login



    def test_logout_user_success(self, driver):
        driver.get(d.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(d.test_email)
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(d.test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.EXIT_BUTTON)).click()

        assert WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(MP.PROFILE_NAME))
        assert WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(MP.AVATAR_BUTTON))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LP.LOGIN_AND_REGISTRATION_BUTTON))




















