from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, locator))
        )
        element.click()

    def send_keys(self, locator, value):
        element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, locator))
        )
        element.clear()
        element.send_keys(value)