
import allure
import pytest

from data import FAQ_COUNT
from pages.main_page import MainPage


class TestFAQ:
    @pytest.mark.parametrize("question_number", range(FAQ_COUNT))
    @allure.title("Открывается ответ на вопрос FAQ №{question_number}")
    def test_faq_answer_is_displayed(self, driver, question_number):
        page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            page.open()

        with allure.step("Закрыть баннер cookies"):
            page.close_cookie_banner()

        with allure.step(f"Открыть вопрос FAQ №{question_number + 1}"):
            page.click_faq_question(question_number)

        with allure.step("Проверить, что ответ отображается и не пустой"):
            answer = page.get_faq_answer(question_number)
            assert answer.strip() != ""
