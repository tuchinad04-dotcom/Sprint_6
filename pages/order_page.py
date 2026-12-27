from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):

    def fill_customer_form(self, data):
        self.type_text(OrderPageLocators.NAME, data["name"])
        self.type_text(OrderPageLocators.SURNAME, data["surname"])
        self.type_text(OrderPageLocators.ADDRESS, data["address"])

        self.type_text(
            OrderPageLocators.METRO_INPUT,
            data["metro"]
        )
        self.click(
            OrderPageLocators.metro_option(data["metro"])
        )

        self.type_text(OrderPageLocators.PHONE, data["phone"])
        self.click(OrderPageLocators.NEXT_BUTTON)

    def fill_order_details(self, data):
        date_field = self.wait_visible(OrderPageLocators.DATE)
        date_field.send_keys(data["date"])
        date_field.send_keys(Keys.ESCAPE)

        self.click(OrderPageLocators.RENTAL_DROPDOWN)
        self.click(
            OrderPageLocators.rental_option(
                data["rental_period"]
            )
        )

        self.click(
            OrderPageLocators.color(data["color"])
        )

        self.type_text(
            OrderPageLocators.COMMENT,
            data["comment"]
        )

        self.click(OrderPageLocators.ORDER_BUTTON)

    def confirm_order(self):
        self.click(OrderPageLocators.CONFIRM_BUTTON)

    def success_message(self):
        return self.get_text(OrderPageLocators.SUCCESS_MESSAGE)