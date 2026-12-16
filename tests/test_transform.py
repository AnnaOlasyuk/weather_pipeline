import pytest
import pandas as pd
import json
import os
from transform import transform_weather

class TestTransformWeather:
    """Тесты для функции transform_weather"""

    def setup_method(self):
        """Создаём тестовый JSON перед каждым тестом"""
        os.makedirs('data/raw', exist_ok=True)
        self.test_data = {
            "daily": {
                "time": ["2026-12-16", "2026-12-17", "2026-12-18"],
                "temperature_2m_max": [2.1, 3.5, 1.8],
                "temperature_2m_min": [-1.2, 0.3, -2.1],
                "precipitation_sum": [0.5, 0.0, 1.2]
            }
        }
        self.test_file = 'data/raw/weather_test.json'
        with open(self.test_file, 'w') as f:
            json.dump(self.test_data, f)

    def teardown_method(self):
        """Удаляем тестовые файлы после каждого теста"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        # Удаляем созданный CSV
        for f in os.listdir('data/processed'):
            if f.startswith('weather_test'):
                os.remove(f'data/processed/{f}')

    def test_transform_creates_csv(self):
        """Тест: функция создаёт CSV файл"""
        result = transform_weather()

        assert result is not None
        assert os.path.exists(result)
        assert result.endswith('.csv')

        # Проверяем содержимое CSV
        df = pd.read_csv(result)
        assert len(df) == 3
        assert list(df.columns) == ['date', 'temp_max', 'temp_min', 'precipitation']

    def test_transform_validates_negative_precipitation(self):
        """Тест: функция выбрасывает ошибку при отрицательных осадках"""
        # Создаём данные с отрицательными осадками
        bad_data = {
            "daily": {
                "time": ["2026-12-16"],
                "temperature_2m_max": [2.1],
                "temperature_2m_min": [-1.2],
                "precipitation_sum": [-5.0]  # Отрицательные осадки!
            }
        }
        with open(self.test_file, 'w') as f:
            json.dump(bad_data, f)

        # Функция должна выбросить ValueError
        with pytest.raises(ValueError, match="Отрицательные осадки"):
            transform_weather()

    def test_transform_validates_empty_dataframe(self):
        """Тест: функция выбрасывает ошибку при пустом DataFrame"""
        # Создаём пустые данные
        empty_data = {"daily": {}}
        with open(self.test_file, 'w') as f:
            json.dump(empty_data, f)

        with pytest.raises(ValueError, match="DataFrame пустой"):
            transform_weather()