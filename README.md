# AKFA Material Price Tracker

An automated material price tracking system built with Python. The project collects Aluminium and PVC prices from Investing.com, stores historical data in SQLite, and displays the results through a Streamlit dashboard.

## Dashboard Preview

![AKFA Material Price Tracker Dashboard](streamlit/assets/dashboard_preview.png)

## Features

- **Automated Data Collection:** Extracts Aluminium and PVC prices using Selenium.
- **Scheduled Updates:** APScheduler runs data collection every 15 minutes.
- **Data Storage:** Stores price records in an SQLite database.
- **Historical Data:** Keeps the latest 7 days of price history.
- **Interactive Dashboard:** Displays current prices, market status, and recent price trends.
- **Price Charts:** Shows daily price history for the last 7 days.
- **Automatic Dashboard Refresh:** Updates the dashboard every 5 minutes.
- **Excel Export:** Allows users to export collected data to Excel.

## Tech Stack

- Python
- Selenium
- APScheduler
- SQLite
- Streamlit
- Pandas
- Altair
- OpenPyXL

## Architecture

```text
Investing.com
      |
      v
Selenium Web Scrapers
      |
      v
Data Processing
      |
      v
SQLite Database
      |
      v
Streamlit Dashboard
      |
      v
Excel Export
```

## Project Structure

```text
akfa_material_price_tracker/
|
|-- database/
|   |-- database.py
|
|-- scheduler/
|   |-- scheduler.py
|
|-- streamlit/
|   |-- assets/
|   |   |-- dashboard_preview.png
|   |-- app.py
|
|-- web_scraper/
|   |-- browser.py
|   |-- aluminium_scraper.py
|   |-- pvc_scraper.py
|
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/jahongir-analyst/akfa_material_price_tracker.git
cd akfa_material_price_tracker
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Run the scheduler in the first terminal:

```bash
python -m scheduler.scheduler
```

Run the Streamlit dashboard in a second terminal:

```bash
python -m streamlit run streamlit/app.py
```

Open the dashboard at:

```text
http://localhost:8501
```

## Update Intervals

| Component | Interval |
|---|---:|
| Price collection | 15 minutes |
| Dashboard refresh | 5 minutes |
| Historical data retention | 7 days |

## Data Source

Price data is collected from [Investing.com](https://www.investing.com/).

The system distinguishes between:

- `updated_at` — the timestamp provided by the data source.
- `fetched_at` — the timestamp when the system collected the data.

Delayed or unavailable market data is identified in the dashboard rather than being presented as a fresh market update.

## Author

**Jahongir Abdullayev**  
Junior Data Analyst | BI Analyst

[GitHub Profile](https://github.com/jahongir-analyst)

---

*This project demonstrates practical skills in web scraping, automated scheduling, data storage, data processing, and dashboard development.*
