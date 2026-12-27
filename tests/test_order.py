import allure
import pytest

from data import ORDER_DATA, URL
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from pages.order_page import OrderPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize(
    "entry_button",
    [
    MainPageLocators.ORDER_BUTTON_TOP,
    MainPageLocators.ORDER_BUTTON_BOTTOM,
    ],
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
@allure.title("Переход на главную страницу Самоката по логотипу")
def test_scooter_logo_redirects_to_homepage(driver):
    main_page = MainPage(driver)

    with allure.step("Открыть главную страницу"):
        main_page.open()

    with allure.step("Закрыть баннер cookies"):
        main_page.close_cookie_banner()

    with allure.step("Нажать на логотип Самоката"):
        main_page.click_scooter_logo()

    with allure.step("Проверить переход на главную страницу"):
        assert main_page.get_current_url() == URL
@allure.title("Переход на главную страницу Дзена по логотипу Яндекса")
def test_yandex_logo_opens_dzen_in_new_tab(driver):
    main_page = MainPage(driver)

    with allure.step("Открыть главную страницу Самоката"):
        main_page.open()

    with allure.step("Закрыть баннер cookies"):
        main_page.close_cookie_banner()

    with allure.step("Запомнить исходную вкладку"):
        original_window = driver.current_window_handle

    with allure.step("Нажать на логотип Яндекса"):
        main_page.click_yandex_logo()

    with allure.step("Переключиться на новую вкладку"):
        WebDriverWait(driver, 10).until(
            EC.number_of_windows_to_be(2)
        )
        new_window = [
            window for window in main_page.get_window_handles()
            if window != original_window
        ][0]
        main_page.switch_to_window(new_window)

    with allure.step("Проверить открытие главной страницы Дзена"):
        WebDriverWait(driver, 15).until(
            EC.url_contains("dzen.ru")
        )
        assert "dzen.ru" in main_page.get_current_url()