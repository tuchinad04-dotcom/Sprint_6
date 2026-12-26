from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def type_text(self, locator, value):
        element = self.find(locator)
        element.clear()
        element.send_keys(value)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
