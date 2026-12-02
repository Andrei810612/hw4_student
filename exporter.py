"""
Отдельный экспортер метрик для демонстрации алерта в Prometheus.

Поднимает HTTP-сервер на :8000 с метриками:
  ml_model_f1_baseline — эталонное F1 (из ноутбука: 0.5714)
  ml_model_f1_current  — F1 на дрифтнутых данных (0.2857)

Запуск: python exporter.py
"""

from prometheus_client import Gauge, start_http_server
import time

F1_BASELINE = 0.5714   # эталонное F1 (reference-данные)
F1_DRIFTED = 0.2857    # F1 на дрифтнутых данных

gauge_baseline = Gauge('ml_model_f1_baseline', 'F1 модели на эталонных данных')
gauge_current = Gauge('ml_model_f1_current', 'Текущее F1 модели в проде')

gauge_baseline.set(F1_BASELINE)
gauge_current.set(F1_DRIFTED)  # имитация: в прод уже пришли дрифтнутые данные

start_http_server(8000)
print("Экспортер: http://localhost:8000/metrics")
print(f"baseline={F1_BASELINE}, current={F1_DRIFTED} -> алерт должен быть FIRING")

while True:
    time.sleep(1)
