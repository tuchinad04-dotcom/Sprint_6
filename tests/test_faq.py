import allure
import pytest

from data import FAQ_COUNT, FAQ_ANSWERS
from pages.main_page import MainPage


class TestFAQ:
    @pytest.mark.parametrize("question_number", range(FAQ_COUNT))
    @allure.title("Проверка точного текста ответа FAQ №{question_number}")
    def test_faq_answer_is_displayed(self, driver, question_number):
        page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            page.open()

        with allure.step("Закрыть баннер cookies"):
            page.close_cookie_banner()

        with allure.step(f"Открыть вопрос FAQ №{question_number + 1}"):
            page.click_faq_question(question_number)

        with allure.step("Проверить точное соответствие текста ответа"):
            answer = page.get_faq_answer(question_number)
            expected_answer = FAQ_ANSWERS[question_number]

            assert answer == expected_answer