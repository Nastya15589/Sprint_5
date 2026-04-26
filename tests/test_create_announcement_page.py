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
        driver.find_element(*LP.login_and_registration_button).click()
        driver.find_element(*LP.input_email_field).send_keys(self.test_email)
        driver.find_element(*LP.input_password_field).send_keys(self.test_password)
        driver.find_element(*LP.create_account_button).click()

        check_text(MP.profile_name, "User.")

        WebDriverWait(driver, 10).until(EC.presence_of_element_located(MP.create_announcement_button)).click()
        ad_title = random_ad_title()
        driver.find_element(*CAP.name).send_keys(ad_title)

        driver.find_element(*CAP.down_arrow_category).click()
        list_category = driver.find_elements(*CAP.category_dropdown)
        random_category = random.choice(list_category)
        random_category.click()

        driver.find_element(*CAP.down_arrow_city).click()
        list_cities = driver.find_elements(*CAP.cities_dropdown)
        random_city = random.choice(list_cities)
        random_city.click()

        driver.find_element(*CAP.radiobutton_bu).click()

        driver.find_element(*CAP.product_description).send_keys(random_ad_description())

        product_price = driver.find_element(*CAP.price)
        driver.execute_script("arguments[0].scrollIntoView();", product_price)

        product_price.send_keys(random_price())

        driver.find_element(*CAP.publish_button).click()
        driver.refresh()

        avatar_button =  WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.avatar_button))
        avatar_button.click()

        ads_gallery = WebDriverWait(driver, 10).until(EC.presence_of_element_located(PP.ads_gallery))
        driver.execute_script("arguments[0].scrollIntoView();", ads_gallery)

        result_ad_title = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(PP.title_announcement)).text
        assert ad_title == result_ad_title, f'Ожидаем {ad_title}, получаем {result_ad_title}'


