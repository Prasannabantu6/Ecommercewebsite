from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_full_flow(driver):

    login = LoginPage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    login.login("testuser@gmail.com", "Password123")
    product.search_product("Phone")
    product.add_to_cart()
    cart.go_to_cart()
    cart.checkout()
