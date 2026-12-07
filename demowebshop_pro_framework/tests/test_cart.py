from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_add_to_cart(driver):
    product = ProductPage(driver)
    cart = CartPage(driver)

    product.search_product("Laptop")
    product.add_to_cart()
    cart.go_to_cart()
