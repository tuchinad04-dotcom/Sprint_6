
from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопки заказа
    ORDER_BUTTON_TOP = (
        By.XPATH,
        "(//button[normalize-space()='Заказать'])[1]"
    )
    ORDER_BUTTON_BOTTOM = (
        By.XPATH,
        "(//button[normalize-space()='Заказать'])[last()]"
    )

    # Вопросы и ответы FAQ
    @staticmethod
    def faq_question(number):
        return (By.ID, f"accordion__heading-{number}")

    @staticmethod
    def faq_answer(number):
        return (By.ID, f"accordion__panel-{number}")

    # Логотипы
    SCOOTER_LOGO = (
    By.CSS_SELECTOR,
    "img[alt='Scooter']"
    )
    
    YANDEX_LOGO = (
    By.CSS_SELECTOR,
    "img[alt='Yandex']"
    )
    # Cookie
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
