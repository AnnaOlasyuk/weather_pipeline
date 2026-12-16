import sqlite3
import pandas as pd
import glob
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def load_to_sqlite():
    files = glob.glob('data/processed/weather_*.csv')
    if not files:
        logger.error("CSV не найден")
        return

    latest_file = max(files, key=os.path.getctime)
    df = pd.read_csv(latest_file)

    if df.empty:
        logger.error("CSV пустой — нечего загружать")
        return

    os.makedirs('data', exist_ok=True)
    
    # Контекстный менеджер — соединение закроется даже при ошибке
    with sqlite3.connect('data/weather.db') as conn:
        df.to_sql('weather', conn, if_exists='replace', index=False)
        
        # Проверяем результат загрузки
        result = pd.read_sql('SELECT COUNT(*) as n FROM weather', conn)
        count = result['n'][0]
        
        # Выводим первую строку для быстрой проверки
        preview = pd.read_sql('SELECT * FROM weather LIMIT 1', conn)
        logger.info(f"Загружено {count} строк в таблицу weather")
        logger.info(f"Пример данных:\n{preview.to_string(index=False)}")

if __name__ == "__main__":
    load_to_sqlite()