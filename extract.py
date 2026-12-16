import requests
import json
import os
import logging
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def extract_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": float(os.getenv("LATITUDE", 59.93)),
        "longitude": float(os.getenv("LONGITUDE", 30.33)),
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": os.getenv("TIMEZONE", "Europe/Moscow"),
        "forecast_days": int(os.getenv("FORECAST_DAYS", 7))
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f"Ошибка запроса к API: {e}")
        return None

    os.makedirs("data/raw", exist_ok=True)
    filename = f"data/raw/weather_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    logger.info(f"Данные сохранены в {filename}")
    return filename

if __name__ == "__main__":
    extract_weather()