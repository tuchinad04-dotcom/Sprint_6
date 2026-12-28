
from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Первая форма
    NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (
        By.XPATH,
        "//input[@placeholder='* Адрес: куда привезти заказ']"
    )
    METRO_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Станция метро']"
    )
    PHONE = (
        By.XPATH,
        "//input[@placeholder='* Телефон: на него позвонит курьер']"
    )
    NEXT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Далее']"
    )

    # Вторая форма
    DATE = (
        By.XPATH,
        "//input[@placeholder='* Когда привезти самокат']"
    )
    RENTAL_DROPDOWN = (By.CSS_SELECTOR, ".Dropdown-control")
    COMMENT = (
        By.XPATH,
        "//input[@placeholder='Комментарий для курьера']"
    )
    ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'Order') or contains(@class,'order')]"
        "//button[normalize-space()='Заказать']"
    )
    CONFIRM_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Да']"
    )
    SUCCESS_MESSAGE = (
        By.XPATH,
        "//*[contains(., 'Заказ оформлен')]"
    )

    # Динамические локаторы
    @staticmethod
    def metro_option(metro):
        return (
            By.XPATH,
            f"//*[contains(@class,'select') or contains(@class,'option')]"
            f"[normalize-space()='{metro}']"
        )

    @staticmethod
    def rental_option(rental_period):
        return (
            By.XPATH,
            f"//*[contains(@class,'Dropdown-option') "
            f"and normalize-space()='{rental_period}']"
        )

    @staticmethod
    def color(color_id):
        return (By.ID, color_id)
