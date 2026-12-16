# 🌤 Weather Pipeline

ETL-пайплайн для сбора и хранения данных о погоде в Санкт-Петербурге. Оркестрируется через Apache Airflow.

## Архитектура

```
Open-Meteo API → extract.py → transform.py → load.py → SQLite
     (JSON)         (raw/)       (processed/)    (weather.db)
```

Пайплайн состоит из трёх этапов:
1. **Extract** — загрузка прогноза на 7 дней с Open-Meteo API (без токенов)
2. **Transform** — парсинг JSON, валидация данных, конвертация в CSV
3. **Load** — запись в SQLite для дальнейшего анализа

## Технологический стек

- **Python 3.10+**
- **Apache Airflow 2.9.3** — оркестрация пайплайна
- **pandas** — обработка табличных данных
- **requests** — HTTP-запросы к API
- **sqlite3** — хранение данных
- **python-dotenv** — управление конфигурацией
- **Docker & Docker Compose** — воспроизводимое окружение

## Структура проекта

```
weather_pipeline/
├── dags/
│   └── weather_dag.py      # DAG Airflow
├── extract.py              # Загрузка данных с API
├── transform.py            # Валидация и трансформация
├── load.py                 # Загрузка в SQLite
├── Dockerfile              # Образ Airflow с зависимостями
├── docker-compose.yml      # Инфраструктура (Airflow + SQLite)
├── requirements.txt        # Python-зависимости
├── .env                    # Конфигурация (не коммитится)
├── .gitignore
└── data/                   # Артефакты (не коммитятся)
    ├── raw/                # Исходные JSON
    ├── processed/          # Очищенные CSV
    └── weather.db          # База данных SQLite
```

## Быстрый старт

### Предварительные требования

- Docker и Docker Compose

### 1. Клонировать репозиторий

```bash
git clone https://github.com/AnnaOlasyuk/weather_pipeline.git
cd weather_pipeline
```

### 2. Создать файл конфигурации

```bash
cp .env.example .env
```

Или создать `.env` вручную:

```env
LATITUDE=59.93
LONGITUDE=30.33
TIMEZONE=Europe/Moscow
FORECAST_DAYS=7
```

### 3. Запустить Airflow

```bash
docker-compose up -d
```

Первый запуск займёт 2-3 минуты (скачивание образа и инициализация БД).

### 4. Открыть веб-интерфейс

Перейди по адресу: http://localhost:8080

- Логин: `admin`
- Пароль: `admin`

### 5. Запустить DAG

1. В интерфейсе Airflow найди DAG `weather_etl_pipeline`
2. Включи его (переключатель слева)
3. Нажми кнопку **Trigger DAG** (треугольник справа)
4. Следи за выполнением задач в графе

### 6. Остановить Airflow

```bash
docker-compose down
```

### Ручной запуск (без Docker)

Если не хочешь использовать Airflow:

```bash
pip install -r requirements.txt
python extract.py && python transform.py && python load.py
```

## Пример данных

Таблица `weather` в `data/weather.db`:

| date       | temp_max | temp_min | precipitation |
|------------|----------|----------|---------------|
| 2026-12-16 | -0.2     | -4.4     | 2.3           |
| 2026-12-17 | 1.5      | -3.1     | 0.0           |

## Валидация данных

Пайплайн проверяет качество данных на этапе трансформации:

- ✅ Пустой DataFrame → ошибка
- ✅ Пропуски в датах → ошибка
- ✅ Температура вне диапазона [-50, +50]°C → предупреждение
- ✅ Отрицательные осадки → ошибка (данные повреждены)
- ✅ Дубликаты по дате → предупреждение

## Что можно улучшить

- [ ] Инкрементальная загрузка вместо `if_exists='replace'`
- [ ] Unit-тесты (pytest)
- [ ] Визуализация данных (matplotlib)
- [ ] Уведомления в Telegram при ошибках DAG

## Автор

[Anna Olasyuk](https://github.com/AnnaOlasyuk)