import random
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import  MainPage as MP, LoginPage as LP, CreateAnnouncementPage as CAP, ProfilePage as PP


class TestCreateAnnouncementPage:
    url = 'https://qa-desk.education-services.ru/'
    test_password = "TestPass123!"
    test_email = "test.user2030@autotest.com"

    def test_create_announcement_authorized_user_success(self, driver, random_price, random_ad_title, random_ad_description, check_url, check_text):

        driver.get(self.url)
        driver.find_element(*LP.LOGIN_AND_REGISTRATION_BUTTON).click()
        driver.find_element(*LP.INPUT_EMAIL_FIELD).send_keys(self.test_email)
        driver.find_element(*LP.INPUT_PASSWORD_FIELD).send_keys(self.test_password)
        driver.find_element(*LP.CREATE_ACCOUNT_BUTTON).click()

        check_text(MP.PROFILE_NAME, "User.")

        WebDriverWait(driver, 10).until(EC.presence_of_element_located(MP.CREATE_ANNOUNCEMENT_BUTTON)).click()
        ad_title = random_ad_title()
        driver.find_element(*CAP.NAME).send_keys(ad_title)

        driver.find_element(*CAP.DOWN_ARROW_CATEGORY).click()
        list_category = driver.find_elements(*CAP.CATEGORY_DROPDOWN)
        random_category = random.choice(list_category)
        random_category.click()

        driver.find_element(*CAP.DOWN_ARROW_CITY).click()
        list_cities = driver.find_elements(*CAP.CITIES_DROPDOWN)
        random_city = random.choice(list_cities)
        random_city.click()

        driver.find_element(*CAP.RADIOBUTTON_BU).click()

        driver.find_element(*CAP.PRODUCT_DESCRIPTION).send_keys(random_ad_description())

        product_price = driver.find_element(*CAP.PRICE)
        driver.execute_script("arguments[0].scrollIntoView();", product_price)

        product_price.send_keys(random_price())

        driver.find_element(*CAP.PUBLISH_BUTTON).click()
        driver.refresh()

        avatar_button =  WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.AVATAR_BUTTON))
        avatar_button.click()

        ads_gallery = WebDriverWait(driver, 10).until(EC.presence_of_element_located(PP.ADS_GALLERY))
        driver.execute_script("arguments[0].scrollIntoView();", ads_gallery)

        result_ad_title = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PP.TITLE_ANNOUNCEMENT)).text
        assert ad_title == result_ad_title, f'Ожидаем {ad_title}, получаем {result_ad_title}'


