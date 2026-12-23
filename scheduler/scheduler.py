import sys
from pathlib import Path

from apscheduler.schedulers.blocking import BlockingScheduler

# Loyiha asosiy papkasini Python import yo'liga qo'shish
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from web_scraper.aluminium_scraper import get_aluminium_price
from web_scraper.pvc_scraper import get_pvc_price

from database.database import (
    create_table,
    add_price,
    delete_old_prices
)

# Avtomatik yangilash vazifasi
def update_prices():

    print("Narxlarni yangilash boshlandi...")

    errors = []

    # Aluminium narxini olish va saqlash
    try:
        aluminium_data = get_aluminium_price()
        add_price(aluminium_data)
        print("Aluminium narxi saqlandi.")

    except Exception as error:
        errors.append(f"Aluminium: {error}")

    # PVC narxini olish va saqlash
    try:
        pvc_data = get_pvc_price()
        add_price(pvc_data)
        print("PVC narxi saqlandi.")

    except Exception as error:
        errors.append(f"PVC: {error}")

    # Eski ma'lumotlarni tozalash
    try:
        delete_old_prices()

    except Exception as error:
        errors.append(f"Database tozalash: {error}")

    # Yakuniy natija
    if errors:
        print("Yangilash jarayonida xatoliklar yuz berdi:")

        for error in errors:
            print(error)

    else:
        print("Barcha narxlar muvaffaqiyatli yangilandi.")

# Scheduler'ni ishga tushirish
if __name__ == "__main__":

    # Database jadvalini yaratish
    create_table()

    # Dastlabki yangilashni darhol bajarish
    update_prices()

    # Scheduler yaratish
    scheduler = BlockingScheduler(
        timezone="Asia/Tashkent"
    )

    # Har 15 daqiqada yangilash
    scheduler.add_job(
        update_prices,
        trigger="interval",
        minutes=15,
        max_instances=1,
        coalesce=True
    )

    print("Scheduler ishga tushdi. Har 15 daqiqada yangilanadi.")

    try:
        scheduler.start()

    except (KeyboardInterrupt, SystemExit):
        print("Scheduler to'xtatildi.")