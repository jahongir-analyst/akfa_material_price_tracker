
# import streamlit as st
# import pandas as pd

# from io import BytesIO
# from datetime import datetime

# from database.database import (
#     create_table,
#     get_prices
# )


# # Database jadvalini yaratish
# create_table()


# # Sahifa sozlamalari
# st.set_page_config(
#     page_title="AKFA Material Price Tracker",
#     page_icon="📊",
#     layout="wide"
# )


# # Vaqtni formatlash
# def format_time(value):
#     if not value:
#         return "Mavjud emas"

#     return datetime.fromisoformat(
#         value.replace("Z", "+00:00")
#     ).strftime("%d.%m.%Y %H:%M:%S")


# # Ilova sarlavhasi
# st.title("AKFA Material Price Tracker")

# st.caption("Aluminium va PVC narxlarini kuzatish tizimi")

# st.info("Ma'lumotlar har 2 daqiqada avtomatik yangilanadi.")


# # Dashboard'ni har 2 daqiqada yangilash
# @st.fragment(run_every=120)
# def dashboard():

#     # Database'dan ma'lumotlarni olish
#     prices = get_prices()

#     # Har bir mahsulotning eng so'nggi ma'lumotini olish
#     latest_prices = {}

#     for price in prices:
#         product_name = price[1]

#         if product_name not in latest_prices:
#             latest_prices[product_name] = price

#     # Mahsulot narxlarini ko'rsatish
#     col1, col2 = st.columns(2)

#     with col1:
#         st.subheader("Aluminium (MAL3)")

#         aluminium = latest_prices.get("Aluminium (MAL3)")

#         if aluminium:
#             st.metric(
#                 label="Joriy narx",
#                 value=f"{aluminium[2]:,.2f}",
#                 delta=f"{aluminium[3]:+,.2f} {aluminium[4]}"
#             )

#             st.caption(f"Bozor holati: {aluminium[6]}")
#             st.caption(f"Sayt yangilagan vaqt: {format_time(aluminium[7])}")
#             st.caption(f"Tizim olgan vaqt: {format_time(aluminium[8])}")

#         else:
#             st.warning("Hozircha Aluminium ma'lumotlari mavjud emas.")

#     with col2:
#         st.subheader("PVC (DPVc1)")

#         pvc = latest_prices.get("PVC (DPVc1)")

#         if pvc:
#             st.metric(
#                 label="Joriy narx",
#                 value=f"{pvc[2]:,.2f}",
#                 delta=f"{pvc[3]:+,.2f} {pvc[4]}"
#             )

#             st.caption(f"Bozor holati: {pvc[6]}")
#             st.caption(f"Sayt yangilagan vaqt: {format_time(pvc[7])}")
#             st.caption(f"Tizim olgan vaqt: {format_time(pvc[8])}")

#         else:
#             st.warning("Hozircha PVC ma'lumotlari mavjud emas.")

#     # 7 kunlik narxlar tarixini ko'rsatish
#     st.divider()
#     st.header("7 kunlik narxlar tarixi")

#     # Database ma'lumotlarini DataFrame'ga o'tkazish
#     df = pd.DataFrame(
#         prices,
#         columns=[
#             "id",
#             "product_name",
#             "price",
#             "change",
#             "change_percent",
#             "price_direction",
#             "market_status",
#             "updated_at",
#             "fetched_at"
#         ]
#     )

#     if not df.empty:

#         # Sana ustunini datetime formatiga o'tkazish
#         df["fetched_at"] = pd.to_datetime(df["fetched_at"])

#         # Har bir kun va mahsulot uchun oxirgi narxni olish
#         daily_prices = (
#             df.sort_values("fetched_at")
#             .groupby(
#                 [
#                     "product_name",
#                     df["fetched_at"].dt.date
#                 ]
#             )
#             .tail(1)
#         )

#         # Aluminium grafigi
#         st.subheader("Aluminium (MAL3)")

#         aluminium_chart = daily_prices[
#             daily_prices["product_name"] == "Aluminium (MAL3)"
#         ]

#         if not aluminium_chart.empty:
#             st.bar_chart(
#                 aluminium_chart.set_index("fetched_at")["price"]
#             )

#         # PVC grafigi
#         st.subheader("PVC (DPVc1)")

#         pvc_chart = daily_prices[
#             daily_prices["product_name"] == "PVC (DPVc1)"
#         ]

#         if not pvc_chart.empty:
#             st.bar_chart(
#                 pvc_chart.set_index("fetched_at")["price"]
#             )

#     else:
#         st.info("Hozircha grafik uchun ma'lumotlar mavjud emas.")

#     # Excel eksport
#     st.divider()

#     excel_buffer = BytesIO()

#     df.to_excel(
#         excel_buffer,
#         index=False,
#         engine="openpyxl"
#     )

#     st.download_button(
#         label="📥 Excel export",
#         data=excel_buffer.getvalue(),
#         file_name="akfa_material_prices.xlsx",
#         mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
#         type="primary",
#         use_container_width=True
#     )


# # Dashboard'ni ishga tushirish
# dashboard()


import base64
import mimetypes
import os
import re
from datetime import datetime
from zoneinfo import ZoneInfo
from html import escape
from io import BytesIO

import altair as alt
import pandas as pd
import streamlit as st

from database.database import create_table, get_prices


# Sahifa sozlamalari — birinchi Streamlit buyrug'i bo'lishi kerak
st.set_page_config(
    page_title="AKFA Material Price Tracker",
    page_icon="📊",
    layout="wide",
)

# Database jadvalini yaratish
create_table()


# Mahsulotlar
ALUMINIUM = "Aluminium (MAL3)"
PVC = "PVC (DPVc1)"

PRODUCTS = {
    ALUMINIUM: {
        "short": "AL",
        "color": "#22c55e",
        "image": "aluminium.png",
    },
    PVC: {
        "short": "PVC",
        "color": "#ef4444",
        "image": "pvc.png",
    },
}

ASSETS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
)

DB_COLUMNS = [
    "id",
    "product_name",
    "price",
    "change",
    "change_percent",
    "price_direction",
    "market_status",
    "updated_at",
    "fetched_at",
]

MUTED = "#94a3b8"
GRID = "#1f2630"
TASHKENT = ZoneInfo("Asia/Tashkent")


# Dizayn
APP_CSS = """
<style>
#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
}

.stApp {
    background: #0b0d12;
    color: #e2e8f0;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Grafik kartalari */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #141821;
    border: 1px solid #232a36 !important;
    border-radius: 16px;
}

/* Sarlavha */
.hero {
    text-align: center;
    margin-bottom: 26px;
}

.hero img {
    height: 56px;
}

.brand {
    font-size: 44px;
    font-weight: 900;
    color: #d71920;
    letter-spacing: -1px;
}

.hero h1 {
    font-size: 34px;
    font-weight: 800;
    color: #ffffff;
    margin: 14px 0 4px 0;
}

.hero p {
    color: #94a3b8;
    font-size: 16px;
    margin: 0;
}

.live {
    display: inline-flex;
    align-items: center;
    gap: 14px;
    margin-top: 18px;
    padding: 9px 18px;
    border: 1px solid #232a36;
    border-radius: 12px;
    background: #141821;
    color: #cbd5e1;
    font-size: 13px;
}

.live b {
    color: #22c55e;
}

.sep {
    width: 1px;
    height: 16px;
    background: #334155;
}

.dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #22c55e;
    margin-right: 6px;
    vertical-align: middle;
}

.dot.off {
    background: #64748b;
}

/* Mahsulot kartalari */
.card {
    background: #141821;
    border: 1px solid #232a36;
    border-radius: 16px;
    padding: 22px 26px;
    box-sizing: border-box;
}

.pcard {
    display: flex;
    align-items: center;
    gap: 24px;
}

.pimg {
    width: 124px;
    flex-shrink: 0;
}

.pimg img {
    width: 100%;
    height: auto;
    display: block;
}

.pbody {
    flex: 1;
    min-width: 0;
}

.ph {
    width: 100%;
    aspect-ratio: 4 / 3;
    border-radius: 12px;
    background: #1c2330;
    color: #94a3b8;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
}

.pname {
    font-size: 18px;
    font-weight: 600;
    color: #f1f5f9;
}

.pprice {
    font-size: 44px;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.1;
    margin-top: 6px;
}

.unit {
    font-size: 16px;
    font-weight: 400;
    color: #94a3b8;
    margin-left: 8px;
}

.pchange {
    font-size: 17px;
    font-weight: 700;
    margin-top: 8px;
}

.up {
    color: #22c55e;
}

.down {
    color: #ef4444;
}

.status-text {
    font-size: 12px;
    margin-top: 10px;
    color: #94a3b8;
    line-height: 1.7;
}

/* Bo'limlar */
.section-title {
    font-size: 19px;
    font-weight: 700;
    color: #f1f5f9;
    margin: 32px 0 14px 0;
}

.chart-title {
    font-size: 16px;
    font-weight: 600;
    color: #f1f5f9;
    margin: 2px 0 4px 0;
}

/* Jadval */
.ptable {
    width: 100%;
    border-collapse: collapse;
    font-size: 14px;
    color: #cbd5e1;
}

.ptable th {
    text-align: left;
    font-weight: 500;
    color: #64748b;
    padding: 12px 14px;
    border-bottom: 1px solid #232a36;
    white-space: nowrap;
}

.ptable td {
    padding: 14px;
    border-bottom: 1px solid #1c2330;
    white-space: nowrap;
}

.ptable tr:last-child td {
    border-bottom: none;
}

.tprod {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #f1f5f9;
}

.tprod img {
    width: 36px;
    height: 36px;
    object-fit: contain;
}

.tprod .ph {
    width: 36px;
    height: 36px;
    aspect-ratio: auto;
    font-size: 10px;
}

.num {
    font-weight: 700;
    color: #ffffff;
}

/* Excel tugmasi */
div[data-testid="stDownloadButton"] button {
    background: #16a34a;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.55rem 1.2rem;
}

div[data-testid="stDownloadButton"] button:hover {
    background: #15803d;
    color: #ffffff;
    border: none;
}
</style>
"""

st.markdown(APP_CSS, unsafe_allow_html=True)


def render_html(markup):
    """HTML kodini Streamlit ichida chiqaradi."""
    st.markdown(
        "".join(line.strip() for line in markup.splitlines()),
        unsafe_allow_html=True,
    )


def asset_uri(filename):
    """Assets papkasidagi rasmni Base64 formatida qaytaradi."""
    path = os.path.join(ASSETS_DIR, filename)

    if not os.path.isfile(path):
        return None

    mime = mimetypes.guess_type(path)[0] or "image/png"

    with open(path, "rb") as file:
        encoded = base64.b64encode(file.read()).decode("utf-8")

    return f"data:{mime};base64,{encoded}"


def product_image(product, placeholder_class="ph"):
    uri = asset_uri(PRODUCTS[product]["image"])

    if uri:
        return f'<img src="{uri}" alt="{escape(product)}">'

    return (
        f'<div class="{placeholder_class}">'
        f'{PRODUCTS[product]["short"]}'
        "</div>"
    )


def to_float(value):
    """Matn ichidan sonni ajratib oladi."""
    if value is None:
        return 0.0

    text = str(value).replace(",", "").replace("−", "-")
    match = re.search(r"[-+]?\d+(?:\.\d+)?", text)

    return float(match.group()) if match else 0.0


def is_live(status):
    text = str(status).lower()
    return "open" in text or "real" in text


def format_time(value):
    """Vaqtni Toshkent vaqtiga o'tkazib formatlaydi."""
    if value is None or pd.isna(value):
        return "Mavjud emas"

    try:
        parsed = pd.Timestamp(value)

        if pd.isna(parsed):
            return "Mavjud emas"

        if parsed.tzinfo is None:
            parsed = parsed.tz_localize(TASHKENT)
        else:
            parsed = parsed.tz_convert(TASHKENT)

        return parsed.strftime("%d.%m.%Y %H:%M")

    except (ValueError, TypeError):
        return str(value)


def latest_by_product(prices):
    """Har bir mahsulotning eng so'nggi qatorini oladi."""
    latest = {}

    for row in prices:
        if row[1] in PRODUCTS and row[1] not in latest:
            latest[row[1]] = row

    return latest


def build_dataframe(prices):
    df = pd.DataFrame(prices, columns=DB_COLUMNS)

    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce",
    )

    fetched = pd.to_datetime(
        df["fetched_at"],
        errors="coerce",
    )

    if fetched.dt.tz is not None:
        fetched = (
            fetched.dt.tz_convert(TASHKENT)
            .dt.tz_localize(None)
        )

    df["fetched_at"] = fetched
    df["sana"] = fetched.dt.normalize()

    return df


def build_daily(df):
    """Har bir mahsulot uchun har kunning oxirgi narxini oladi."""
    clean = df.dropna(subset=["sana", "price"])

    return (
        clean.sort_values("fetched_at")
        .groupby(
            ["product_name", "sana"],
            as_index=False,
        )
        .tail(1)
    )


def week_data(daily, product, end):
    """Oxirgi 7 kunni to'liq sana o'qi bilan qaytaradi."""
    days = pd.date_range(end=end, periods=7, freq="D")

    if daily.empty:
        prices = pd.Series(dtype=float)
    else:
        prices = (
            daily[daily["product_name"] == product]
            .set_index("sana")["price"]
        )

    data = pd.DataFrame({
        "sana": days,
        "price": prices.reindex(days).to_numpy(),
    })

    data["label"] = data["sana"].dt.strftime("%d.%m")

    return data


def bar_chart(data, color):
    """7 kunlik ustunli grafik."""
    valid = data["price"].dropna()

    upper = float(valid.max()) * 1.05
    if upper <= 0:
        upper = 1.0

    return (
        alt.Chart(data)
        .mark_bar(
            color=color,
            size=38,
            cornerRadiusTopLeft=4,
            cornerRadiusTopRight=4,
        )
        .encode(
            x=alt.X(
                "label:N",
                sort=list(data["label"]),
                title=None,
                axis=alt.Axis(
                    labelAngle=0,
                    tickSize=0,
                    domain=False,
                ),
            ),
            y=alt.Y(
                "price:Q",
                title=None,
                scale=alt.Scale(
                    domain=[0, upper],
                    nice=False,
                ),
                axis=alt.Axis(
                    format=",.0f",
                    tickCount=5,
                    domain=False,
                    gridColor=GRID,
                ),
            ),
            tooltip=[
                alt.Tooltip(
                    "sana:T",
                    title="Sana",
                    format="%d.%m.%Y",
                ),
                alt.Tooltip(
                    "price:Q",
                    title="Narx",
                    format=",.2f",
                ),
            ],
        )
        .properties(
            height=260,
            background="transparent",
        )
        .configure_view(strokeWidth=0)
        .configure_axis(
            labelColor=MUTED,
            labelFontSize=12,
        )
    )


def build_excel(df):
    buffer = BytesIO()

    df.drop(
        columns=["sana"],
        errors="ignore",
    ).to_excel(
        buffer,
        index=False,
        engine="openpyxl",
    )

    return buffer.getvalue()


def render_header():
    logo = asset_uri("akfa_logo.png")

    logo_html = (
        f'<img src="{logo}" alt="AKFA">'
        if logo
        else '<div class="brand">akfa</div>'
    )

    now = datetime.now(TASHKENT).strftime(
        "%d.%m.%Y, %H:%M"
    )

    render_html(
        f'<div class="hero">{logo_html}'
        "<h1>AKFA Material Price Tracker</h1>"
        "<p>Aluminium va PVC narxlarini kuzatish tizimi</p>"
        '<div class="live">'
        '<span><span class="dot"></span><b>Live Data</b></span>'
        '<span class="sep"></span>'
        "<span>Har 2 daqiqada yangilanadi</span>"
        '<span class="sep"></span>'
        f"<span>🕒 Bugun: {now}</span>"
        "</div></div>"
    )


def product_card(product, row):
    color = PRODUCTS[product]["color"]
    accent = f"border-left: 5px solid {color};"

    if row is None:
        return (
            f'<div class="card" style="{accent}">'
            f'<div class="pname">{escape(product)}</div>'
            "<div class='pchange' style='color:#94a3b8;'>"
            "Ma'lumot yo'q"
            "</div></div>"
        )

    price = to_float(row[2])
    change = to_float(row[3])
    percent = to_float(row[4])

    status = str(row[6])
    live = is_live(status)

    cls = "up" if change >= 0 else "down"
    arrow = "▲" if change >= 0 else "▼"

    status_class = "dot" if live else "dot off"

    if live:
        status_label = "Real-time Data"
    else:
        status_label = f"{status} — oxirgi mavjud narx"

    updated_at = format_time(row[7])

    return (
        f'<div class="card pcard" style="{accent}">'
        f'<div class="pimg">{product_image(product)}</div>'
        '<div class="pbody">'
        f'<div class="pname">{escape(product)}</div>'
        f'<div class="pprice">{price:,.2f}'
        '<span class="unit">USD/tonna</span></div>'
        f'<div class="pchange {cls}">'
        f'{arrow} {change:+,.2f} &nbsp; {percent:+.2f}%'
        "</div>"
        '<div class="status-text">'
        f'<span class="{status_class}"></span>'
        f'{escape(status_label)}'
        f'<br>Sayt yangilagan: {updated_at}'
        "</div>"
        "</div></div>"
    )


def render_products(latest):
    col1, col2 = st.columns(2)

    for col, product in zip((col1, col2), PRODUCTS):
        with col:
            render_html(
                product_card(product, latest.get(product))
            )


def render_charts(daily, end):
    col1, col2 = st.columns(2)

    for col, product in zip((col1, col2), PRODUCTS):
        with col:
            with st.container(border=True):
                render_html(
                    f'<div class="chart-title">'
                    f'{escape(product)}</div>'
                )

                data = week_data(daily, product, end)

                if data["price"].notna().any():
                    st.altair_chart(
                        bar_chart(
                            data,
                            PRODUCTS[product]["color"],
                        ),
                        width="stretch",
                    )
                else:
                    st.info("Grafik uchun ma'lumot yo'q.")


def table_row(product, row):
    change = to_float(row[3])
    percent = to_float(row[4])

    cls = "up" if change >= 0 else "down"
    arrow = "▲" if change >= 0 else "▼"
    dot = "dot" if is_live(row[6]) else "dot off"

    return (
        "<tr>"
        f'<td><div class="tprod">'
        f'{product_image(product, "ph")}'
        f'<span>{escape(product)}</span></div></td>'
        f'<td class="num">{to_float(row[2]):,.2f}</td>'
        f'<td class="{cls}">{arrow} {change:+,.2f}</td>'
        f'<td class="{cls}">{arrow} {percent:+.2f}%</td>'
        f'<td><span class="{dot}"></span>'
        f'{escape(str(row[6]))}</td>'
        f"<td>{format_time(row[7])}</td>"
        f"<td>{format_time(row[8])}</td>"
        "</tr>"
    )


def render_table(latest):
    rows = "".join(
        table_row(product, latest[product])
        for product in PRODUCTS
        if product in latest
    )

    if not rows:
        st.info("Jadval uchun ma'lumot yo'q.")
        return

    render_html(
        '<div class="card">'
        '<table class="ptable"><thead><tr>'
        "<th>Mahsulot</th>"
        "<th>Narx</th>"
        "<th>O'zgarish</th>"
        "<th>Foiz</th>"
        "<th>Bozor holati</th>"
        "<th>Sayt yangilagan</th>"
        "<th>Tizim olgan</th>"
        f"</tr></thead><tbody>{rows}</tbody></table></div>"
    )


def render_export(df):
    _, mid, _ = st.columns([3, 1, 3])

    with mid:
        st.download_button(
            "📥 Excel export",
            data=build_excel(df),
            file_name="akfa_material_prices.xlsx",
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
            width="stretch",
        )


@st.fragment(run_every=120)
def dashboard():
    # Har 2 daqiqada faqat dashboard yangilanadi
    prices = get_prices()

    df = build_dataframe(prices)
    daily = build_daily(df)
    latest = latest_by_product(prices)

    end = (
        pd.Timestamp.now(tz=TASHKENT)
        .tz_localize(None)
        .normalize()
    )

    render_header()
    render_products(latest)

    render_html(
        '<div class="section-title">'
        "7 kunlik narxlar tarixi</div>"
    )
    render_charts(daily, end)

    render_html(
        '<div class="section-title">'
        "So'nggi ma'lumotlar</div>"
    )
    render_table(latest)

    render_export(df)


dashboard()