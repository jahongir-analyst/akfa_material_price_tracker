from selenium.webdriver.common.by import By
from web_scraper.browser import initialize_browser

def get_aluminium_price():
    # Chrome brauzerini ishga tushirish
    driver = initialize_browser()

    try:
        # Aluminium sahifasini ochish
        driver.get("https://www.investing.com/commodities/aluminum")

        # Mahsulot nomini olish
        product_name = driver.find_element(
            By.CSS_SELECTOR, "h1"
        ).text

        # Joriy narxni olish
        price = driver.find_element(
            By.CSS_SELECTOR, '[data-test="instrument-price-last"]'
        ).text

        # Narx o'zgarishini olish
        change = driver.find_element(
            By.CSS_SELECTOR, '[data-test="instrument-price-change"]'
        ).text

        # Narx o'zgarishi foizini olish
        change_percent = driver.find_element(
            By.CSS_SELECTOR, '[data-test="instrument-price-change-percent"]'
        ).text

        # Bozor holatini olish
        market_status = driver.find_element(
            By.CSS_SELECTOR, '[data-test="trading-state-label"]'
        ).text

        # Saytdagi yangilanish vaqtini olish
        updated_at = driver.find_element(
            By.CSS_SELECTOR, '[data-test="trading-time-label"]'
        ).get_attribute("datetime")

        # Narx yo'nalishini aniqlash
        change_value = float(
            change.replace(",", "").replace("−", "-")
        )

        if change_value > 0:
            price_direction = "up"
        elif change_value < 0:
            price_direction = "down"
        else:
            price_direction = "unchanged"

        # Barcha ma'lumotlarni qaytarish
        return {
            "product_name": product_name,
            "price": price,
            "change": change,
            "change_percent": change_percent,
            "price_direction": price_direction,
            "market_status": market_status,
            "updated_at": updated_at
        }

    finally:
        # Brauzerni yopish
        driver.quit()