import time

from pages.base_page import BasePage
from utilities.step_logger import step

class CartPage(BasePage):

    CART_LINK = "//span[@class='cart-label']"
    CHECKOUT_BTN = "//button[@id='checkout']"
    ADD_TO_CART = "(//input[@value='Add to cart'])[1]"

    @step("Click Cart Link")
    def click_cart_link(self):
        self.click(self.CART_LINK)

    @step("Click Add To Cart")
    def click_add_to_cart(self):
        self.click(self.ADD_TO_CART)

    @step("Wait for 2 seconds")
    def wait_for_cart_update(self):
        time.sleep(2)

    @step("Click Checkout Button")
    def click_checkout_button(self):
        self.click(self.CHECKOUT_BTN)

    def go_to_cart(self):
        self.click_cart_link()
        self.click_add_to_cart()
        self.wait_for_cart_update()
        self.click_cart_link()

    def checkout(self):
        self.click_checkout_button()