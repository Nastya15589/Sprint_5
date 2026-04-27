from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import  MainPage as MP
import data as d


class TestMainPage:

    def test_create_announcement_unauthorized_user_show_message(self, driver):
        driver.get(d.url)
        driver.find_element(*MP.CREATE_ANNOUNCEMENT_BUTTON).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MP.MESSAGE_UNAUTHORIZED_USER))