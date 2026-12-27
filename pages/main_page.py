from data import URL
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    def open(self):
        self.open_url(URL)

    def click_order(self, locator):
        self.click(locator)

    def click_faq_question(self, number):
        self.click(MainPageLocators.faq_question(number))

    def get_faq_answer(self, number):
        return self.get_text(
            MainPageLocators.faq_answer(number)
        )

    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)

    def close_cookie_banner(self):
        self.click(MainPageLocators.COOKIE_BUTTON)
    def get_current_url(self):
        return self.driver.current_url
    def get_window_handles(self):
        return self.driver.window_handles
    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)