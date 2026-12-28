
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        self.driver.get(url)

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def type_text(self, locator, value):
        element = self.find(locator)
        element.clear()
        element.send_keys(value)

    def wait_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def get_text(self, locator):
        return self.wait_visible(locator).text
    
    def get_current_url(self):
        return self.driver.current_url

    def get_current_window_handle(self):
        return self.driver.current_window_handle

    def wait_for_window_count(self, count):
        self.wait.until(
            EC.number_of_windows_to_be(count)
        )

    def switch_to_new_window(self, original_window):
        self.wait_for_window_count(2)

        new_window = [
            window for window in self.driver.window_handles
            if window != original_window
        ][0]

        self.driver.switch_to.window(new_window)

    def wait_for_url_contains(self, url_part):
        self.wait.until(
            EC.url_contains(url_part)
        )
        