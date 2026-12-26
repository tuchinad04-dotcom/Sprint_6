
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class OrderPage(BasePage):
    # Первая форма
    NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")

    # Вторая форма
    DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_DROPDOWN = (By.CSS_SELECTOR, ".Dropdown-control")
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'Order') or contains(@class,'order')]"
        "//button[normalize-space()='Заказать']"
    )
    CONFIRM_BUTTON = (By.XPATH, "//button[normalize-space()='Да']")
    SUCCESS_MESSAGE = (By.XPATH, "//*[contains(., 'Заказ оформлен')]")

    def fill_customer_form(self, data):
        self.type_text(self.NAME, data["name"])
        self.type_text(self.SURNAME, data["surname"])
        self.type_text(self.ADDRESS, data["address"])

        self.type_text(self.METRO_INPUT, data["metro"])

        metro_option = (
            By.XPATH,
            f"//*[contains(@class,'select') or contains(@class,'option')]"
            f"[normalize-space()='{data['metro']}']"
        )
        self.click(metro_option)

        self.type_text(self.PHONE, data["phone"])
        self.click(self.NEXT_BUTTON)

    def fill_order_details(self, data):
        # Вводим дату доставки
        date_field = self.wait_visible(self.DATE)
        date_field.send_keys(data["date"])

        # Закрываем календарь клавишей Escape
        date_field.send_keys(Keys.ESCAPE)

        # Выбираем срок аренды
        self.click(self.RENTAL_DROPDOWN)

        rental_option = (
            By.XPATH,
            f"//*[contains(@class,'Dropdown-option') "
            f"and normalize-space()='{data['rental_period']}']"
        )
        self.click(rental_option)

        # Выбираем цвет самоката
        color_locator = (By.ID, data["color"])
        self.click(color_locator)

        # Заполняем комментарий
        self.type_text(self.COMMENT, data["comment"])

        # Нажимаем Заказать
        self.click(self.ORDER_BUTTON)

    def confirm_order(self):
        self.click(self.CONFIRM_BUTTON)

    def success_message(self):
        return self.wait_visible(self.SUCCESS_MESSAGE).text
