import json
import pandas as pd
import glob
import os
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def transform_weather():
    files = glob.glob('data/raw/weather_*.json')
    if not files:
        logger.error("JSON не найден")
        return None

    latest_file = max(files, key=os.path.getctime)
    with open(latest_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Извлекаем данные
    daily = data.get("daily", {})
    df = pd.DataFrame({
        "date": daily.get("time", []),
        "temp_max": daily.get("temperature_2m_max", []),
        "temp_min": daily.get("temperature_2m_min", []),
        "precipitation": daily.get("precipitation_sum", [])
    })

    # Валидация данных
    if df.empty:
        raise ValueError("DataFrame пустой — API не вернул данные")
    
    if df['date'].isnull().any():
        raise ValueError("Пустые даты в данных")
    
    if not ((df['temp_max'] >= -50) & (df['temp_max'] <= 50)).all():
        logger.warning("Есть экстремальные значения температуры (вне диапазона -50..+50)")
    
    if (df['precipitation'] < 0).any():
        raise ValueError("Отрицательные осадки — данные повреждены")
    
    if df['date'].duplicated().any():
        logger.warning("Найдены дубликаты по дате")

    # Сохранение
    os.makedirs("data/processed", exist_ok=True)
    filename = f"data/processed/weather_{datetime.now().strftime('%Y%m%d')}.csv"
    df.to_csv(filename, index=False)
    
    logger.info(f"Трансформировано {len(df)} строк → {filename}")
    return filename

if __name__ == "__main__":
    transform_weather()