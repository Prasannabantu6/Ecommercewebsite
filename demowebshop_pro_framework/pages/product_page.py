from pages.base_page import BasePage
from utilities.step_logger import step

class ProductPage(BasePage):

    SEARCH_BOX = "//input[@id='small-searchterms']"
    SEARCH_BTN = "//input[@value='Search']"
    ADD_TO_CART = "(//input[@value='Add to cart'])[2]"

    @step("Enter Product Name")
    def enter_product(self, product):
        self.send_keys(self.SEARCH_BOX, product)

    @step("Click Search")
    def click_search(self):
        self.click(self.SEARCH_BTN)

    @step("Add Product to Cart")
    def add_to_cart(self):
        self.click(self.ADD_TO_CART)

    def search_product(self, product):
        self.enter_product(product)
        self.click_search()