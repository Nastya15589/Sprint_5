from locators import  MainPage as MP
import data as d


class TestMainPage:

    def test_create_announcement_unauthorized_user_show_message(self, driver, check_web_element_visible):
        driver.get(d.url)
        driver.find_element(*MP.CREATE_ANNOUNCEMENT_BUTTON).click()

        check_web_element_visible(MP.MESSAGE_UNAUTHORIZED_USER)
