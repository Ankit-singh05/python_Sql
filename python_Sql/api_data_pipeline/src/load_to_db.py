import sqlite3
import json
import os
import sys

# Add the src directory to the python path to allow imports if run directly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from fetch_api import fetch_data
except ImportError:
    # Fallback for when running from root
    from src.fetch_api import fetch_data

# Load config
CONFIG_PATH = os.path.join(os.path.dirname(__file__), '../config/db_config.json')

def load_config():
    with open(CONFIG_PATH, 'r') as f:
        return json.load(f)

def create_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            username TEXT,
            email TEXT,
            city TEXT,
            company_name TEXT
        )
    ''')

def insert_data(cursor, data):
    for user in data:
        cursor.execute('''
            INSERT OR REPLACE INTO users (id, name, username, email, city, company_name)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            user['id'],
            user['name'],
            user['username'],
            user['email'],
            user['address']['city'],
            user['company']['name']
        ))

def main():
    try:
        config = load_config()
    except FileNotFoundError:
        print(f"Config file not found at {CONFIG_PATH}")
        return

    db_path = os.path.join(os.path.dirname(__file__), '..', config['database_name'])
    
    url = "https://jsonplaceholder.typicode.com/users"
    print(f"Fetching data from {url}...")
    data = fetch_data(url)
    
    if data:
        print(f"Fetched {len(data)} records. Connecting to database...")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        create_table(cursor)
        insert_data(cursor, data)
        
        conn.commit()
        print("Data inserted successfully.")
        
        # Verify
        cursor.execute("SELECT COUNT(*) FROM users")
        count = cursor.fetchone()[0]
        print(f"Total records in DB: {count}")
        
        conn.close()
    else:
        print("No data fetched.")

if __name__ == "__main__":
    main()
