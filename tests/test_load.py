import pytest
import pandas as pd
import sqlite3
import os
from load import load_to_sqlite

class TestLoadToSqlite:
    """Тесты для функции load_to_sqlite"""

    def setup_method(self):
        """Создаём тестовый CSV перед каждым тестом"""
        os.makedirs('data/processed', exist_ok=True)
        self.test_df = pd.DataFrame({
            'date': ['2026-12-16', '2026-12-17'],
            'temp_max': [2.1, 3.5],
            'temp_min': [-1.2, 0.3],
            'precipitation': [0.5, 0.0]
        })
        self.test_file = 'data/processed/weather_test.csv'
        self.test_df.to_csv(self.test_file, index=False)
        
        self.test_db = 'data/test_weather.db'

    def teardown_method(self):
        """Удаляем тестовые файлы после каждого теста"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_load_with_real_sqlite(self):
        """Тест: функция реально записывает данные в SQLite"""
        import load
        original_db = load.DB_PATH
        load.DB_PATH = self.test_db

        try:
            load_to_sqlite()

            assert os.path.exists(self.test_db)
            
            with sqlite3.connect(self.test_db) as conn:
                df = pd.read_sql('SELECT * FROM weather', conn)
                assert len(df) == 2
                assert list(df.columns) == ['date', 'temp_max', 'temp_min', 'precipitation']
        finally:
            load.DB_PATH = original_db