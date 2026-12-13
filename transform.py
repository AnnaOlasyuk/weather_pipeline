import json
import pandas as pd
import glob
import os
from datetime import datetime

def transform_weather():
    files = glob.glob('data/raw/weather_*.json')
    if not files:
        print("❌ JSON не найден")
        return
    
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
    
    os.makedirs("data/processed", exist_ok=True)
    filename = f"data/processed/weather_{datetime.now().strftime('%Y%m%d')}.csv"
    df.to_csv(filename, index=False)
    print(f"✅ Данные трансформированы и сохранены в {filename}")
    return filename

if __name__ == "__main__":
    transform_weather()