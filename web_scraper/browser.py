from selenium import webdriver

def initialize_browser():
    # Chrome brauzerini ishga tushirish
    driver = webdriver.Chrome()

    # WebDriver obyektini qaytarish
    return driver