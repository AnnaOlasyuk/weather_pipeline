import requests
import json
import os
from datetime import datetime

def extract_weather():
    # Открытый API погоды (без токенов)
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 59.93,  # Санкт-Петербург
        "longitude": 30.33,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "Europe/Moscow",
        "forecast_days": 7
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    os.makedirs("data/raw", exist_ok=True)
    filename = f"data/raw/weather_{datetime.now().strftime('%Y%m%d')}.json"
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Данные сохранены в {filename}")
    return filename

if __name__ == "__main__":
    extract_weather()