from locators import  MainPage as MP


class TestMainPage:
    url = 'https://qa-desk.education-services.ru/'
    test_password = "TestPass123!"
    test_email = "test.user2024@autotest.com"

    def test_create_announcement_unauthorized_user_show_message(self, driver, check_web_element_visible):
        driver.get(self.url)
        driver.find_element(*MP.CREATE_ANNOUNCEMENT_BUTTON).click()

        check_web_element_visible(MP.MESSAGE_UNAUTHORIZED_USER)
