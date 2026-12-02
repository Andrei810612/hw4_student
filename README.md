# ДЗ 4 — мониторинг ML-модели

Мое решение 4 домашки. Смысл: обучить модель кредитного скоринга, потом
"сломать" данные (симулировать дрифт), поймать это автоматически и получить
алерт, когда качество модели проседает.

## Что тут лежит

- `hw4_monitoring.ipynb` — весь ход решения, все 6 шагов с выводами
- `exporter.py` — отдельный скрипт-экспортер метрик (для демо алерта)
- `prometheus/` — конфиг прометеуса и правило алерта
- `reports/evidently_drift_report.html` — отчет evidently по дрифту
- `docs/prometheus_alert_firing.png` — скрин, где алерт сработал
- `ДЗ_4_презентация.pptx` — презентация

## Как запустить

```
pip install -r requirements.txt
```

Дальше просто прогоняете ноутбук целиком (Run All).

Если хочется увидеть алерт вживую:

```
python exporter.py
docker run --rm -p 9090:9090 -v ${PWD}/prometheus/prometheus.yml:/etc/prometheus/prometheus.yml -v ${PWD}/prometheus/alert_rules.yml:/etc/prometheus/alert_rules.yml prom/prometheus
```

потом зайти на http://localhost:9090/alerts — алерт ModelF1Degradation
будет в состоянии FIRING, потому что f1 на дрифтнутых данных просел
с 0.57 до 0.29 (правило: текущий f1 < эталон * 0.9).

## Вариант без установки Python — всё в Docker

Если не хочется ставить библиотеки, есть docker-compose:

```
docker compose up
```

Поднимется экспортер (контейнер app) и Prometheus с алертом.
Через ~20 секунд на http://localhost:9090/alerts алерт будет FIRING.
Выключить: docker compose down.

## Коротко что получилось

- датасет credit-g (1000 заявок), модель catboost, f1 на тесте 0.5714
- дрифт: age +5, доля дефолтов 30% -> 50%, перемешал checking_status и
  credit_history (имитация концепт-дрифта)
- evidently нашел дрифт по 3 признакам из 20
- fairness по полу: disparate impact 0.903, дискриминации нет
- алерт в prometheus срабатывает когда f1 падает больше чем на 10% от эталона
