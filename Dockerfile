FROM apache/airflow:2.9.3

USER root

# Устанавливаем системные зависимости
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER airflow

# Копируем и устанавливаем Python-зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем код пайплайна
COPY extract.py /opt/airflow/extract.py
COPY transform.py /opt/airflow/transform.py
COPY load.py /opt/airflow/load.py