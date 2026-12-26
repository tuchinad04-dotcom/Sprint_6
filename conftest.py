import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    # Selenium 4 использует Selenium Manager для поиска/загрузки драйвера.
    browser = webdriver.Firefox()
    browser.maximize_window()
    yield browser
    browser.quit()
