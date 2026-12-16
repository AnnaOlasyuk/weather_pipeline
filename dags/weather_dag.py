from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# Добавляем корень проекта в PYTHONPATH, чтобы импортировать наши скрипты
sys.path.append('/opt/airflow')

from extract import extract_weather
from transform import transform_weather
from load import load_to_sqlite

default_args = {
    'owner': 'anna',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'weather_etl_pipeline',
    default_args=default_args,
    description='ETL пайплайн для сбора погоды с Open-Meteo API',
    schedule_interval='@daily',  # запуск каждый день в 00:00
    start_date=datetime(2026, 1, 1),
    catchup=False,  # не запускать за пропущенные дни
    tags=['weather', 'etl'],
) as dag:

    extract_task = PythonOperator(
        task_id='extract_weather_data',
        python_callable=extract_weather,
    )

    transform_task = PythonOperator(
        task_id='transform_and_validate',
        python_callable=transform_weather,
    )

    load_task = PythonOperator(
        task_id='load_to_sqlite',
        python_callable=load_to_sqlite,
    )

    # Определяем зависимости: extract → transform → load
    extract_task >> transform_task >> load_task