import sqlite3
import pandas as pd
import glob
import os

def load_to_sqlite():
    files = glob.glob('data/processed/weather_*.csv')
    if not files:
        print("❌ CSV не найден")
        return
    
    latest_file = max(files, key=os.path.getctime)
    df = pd.read_csv(latest_file)
    
    conn = sqlite3.connect('data/weather.db')
    df.to_sql('weather', conn, if_exists='replace', index=False)
    conn.close()
    
    print(f"✅ Данные загружены в SQLite (таблица weather)")

if __name__ == "__main__":
    load_to_sqlite()