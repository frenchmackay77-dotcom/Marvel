# marvel_reading_orders

Small project to scrape and cache Marvel reading-order seed lists for downstream parsing and UI work.

## Setup


1. Create and activate a virtual environment (PowerShell example):
    ```powershell
    cd C:\path\to\marvel_reading_orders
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -U pip
    pip install requests beautifulsoup4