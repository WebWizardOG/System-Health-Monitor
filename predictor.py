def detect_anomaly(metrics, baseline, threshold=20):
    alerts = []
    for key in metrics:
        if key in baseline:
            if abs(metrics[key] - baseline[key]) > threshold:
                alerts.append(f"⚠️ Abnormal {key.upper()} usage detected")
    return alerts
