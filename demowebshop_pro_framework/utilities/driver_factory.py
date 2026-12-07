from selenium import webdriver
from config.config import HEADLESS

def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    if HEADLESS:
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    return driver
