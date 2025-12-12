# API Data Pipeline

This project fetches user data from a public API and stores it in a SQLite database.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the pipeline:
   ```bash
   python src/load_to_db.py
   ```

## Structure

- `src/fetch_api.py`: Handles API requests.
- `src/load_to_db.py`: Main script to fetch data and load into DB.
- `config/db_config.json`: Database configuration.
