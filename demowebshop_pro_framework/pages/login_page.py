from pages.base_page import BasePage
from utilities.step_logger import step

class LoginPage(BasePage):

    LOGIN_LINK = "//a[text()='Log in']"
    EMAIL = "//input[@id='Email']"
    PASSWORD = "//input[@id='Password']"
    LOGIN_BTN = "//input[@value='Log in']"

    @step("Click Login Link")
    def click_login_link(self):
        self.click(self.LOGIN_LINK)

    @step("Enter Email")
    def enter_email(self, email):
        self.send_keys(self.EMAIL, email)

    @step("Enter Password")
    def enter_password(self, password):
        self.send_keys(self.PASSWORD, password)

    @step("Click Login Button")
    def click_login_button(self):
        self.click(self.LOGIN_BTN)

    def login(self, email, password):
        self.click_login_link()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()