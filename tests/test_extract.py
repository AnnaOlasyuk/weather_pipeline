import pytest
from unittest.mock import patch, MagicMock
import requests 
import json
import os
from extract import extract_weather

class TestExtractWeather:
    """Тесты для функции extract_weather"""

    @patch('extract.requests.get')
    def test_extract_creates_json_file(self, mock_get):
        """Тест: функция создаёт JSON файл после успешного запроса"""
        # Мокаем ответ API
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "daily": {
                "time": ["2026-12-16", "2026-12-17"],
                "temperature_2m_max": [2.1, 3.5],
                "temperature_2m_min": [-1.2, 0.3],
                "precipitation_sum": [0.5, 0.0]
            }
        }
        mock_get.return_value = mock_response

        # Вызываем функцию
        result = extract_weather()

        # Проверяем, что файл создан
        assert result is not None
        assert os.path.exists(result)
        assert result.endswith('.json')

        # Проверяем содержимое
        with open(result, 'r') as f:
            data = json.load(f)
        assert "daily" in data
        assert len(data["daily"]["time"]) == 2

        # Чистим тестовый файл
        os.remove(result)

    @patch('extract.requests.get')
    def test_extract_handles_api_error(self, mock_get):
        """Тест: функция возвращает None при ошибке API"""
        # Мокаем ошибку API
        mock_get.side_effect = requests.exceptions.RequestException("API unavailable")

        result = extract_weather()

        # Функция должна вернуть None, а не упасть
        assert result is None