import time
from monitor import collect_metrics
from analyzer import update_history, get_baseline
from predictor import detect_anomaly

print("Starting System Health Monitor...\n")

while True:
    metrics = collect_metrics()
    update_history(metrics)
    baseline = get_baseline()
    alerts = detect_anomaly(metrics, baseline)

    print("Metrics:", metrics)
    if alerts:
        for alert in alerts:
            print(alert)

    time.sleep(3)
