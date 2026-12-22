from web_scraper.aluminium_scraper import get_aluminium_price


# Aluminium ma'lumotlarini olish
data = get_aluminium_price()

# Natijani chiqarish
for key, value in data.items():
    print(f"{key}: {value}")