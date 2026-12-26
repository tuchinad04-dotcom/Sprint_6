import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.mark.parametrize(
    "entry_button",
    [MainPage.ORDER_BUTTON_TOP, MainPage.ORDER_BUTTON_BOTTOM],
    ids=["top_order_button", "bottom_order_button"],
)
@pytest.mark.parametrize("order_data", ORDER_DATA, ids=["customer_1", "customer_2"])
@allure.title("Позитивный сценарий оформления заказа")
def test_create_order(driver, entry_button, order_data):
    main_page = MainPage(driver)
    order_page = OrderPage(driver)

    with allure.step("Открыть главную страницу"):
        main_page.open()
    with allure.step("Закрыть баннер cookies"):
        main_page.close_cookie_banner()

    with allure.step("Нажать выбранную кнопку «Заказать»"):
        main_page.click_order(entry_button)

    with allure.step("Заполнить первую часть формы"):
        order_page.fill_customer_form(order_data)

    with allure.step("Заполнить детали заказа"):
        order_page.fill_order_details(order_data)

    with allure.step("Подтвердить оформление заказа"):
        order_page.confirm_order()

    with allure.step("Проверить сообщение об успешном создании заказа"):
        message = order_page.success_message()
        assert "Заказ оформлен" in message
