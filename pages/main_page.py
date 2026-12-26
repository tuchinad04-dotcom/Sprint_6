from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):
    URL = "https://qa-scooter.praktikum-services.ru/"

    # Кнопки различаются положением на странице.
    ORDER_BUTTON_TOP = (By.XPATH, "(//button[normalize-space()='Заказать'])[1]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[normalize-space()='Заказать'])[last()]")

    def open(self):
        self.driver.get(self.URL)

    def click_order(self, locator):
        self.click(locator)

    @staticmethod
    def faq_question(number):
        return (By.ID, f"accordion__heading-{number}")

    @staticmethod
    def faq_answer(number):
        return (By.ID, f"accordion__panel-{number}")

    def click_faq_question(self, number):
        self.click(self.faq_question(number))

    def get_faq_answer(self, number):
        return self.wait_visible(self.faq_answer(number)).text

    def click_scooter_logo(self):
        # При необходимости уточни селектор через DevTools.
        self.click((By.CSS_SELECTOR, "a.Header_LogoScooter__"))

    def click_yandex_logo(self):
        # При необходимости уточни селектор через DevTools.
        self.click((By.CSS_SELECTOR, "a.Header_LogoYandex__"))
    def close_cookie_banner(self):
        cookie_button = self.driver.find_element(
        By.ID,
        "rcc-confirm-button"
    )
        cookie_button.click()