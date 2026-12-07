from pages.login_page import LoginPage

def test_login(driver):
    login = LoginPage(driver)
    login.login("testuser@gmail.com", "Password123")
