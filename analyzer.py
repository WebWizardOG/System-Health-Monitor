import statistics

history = {"cpu": [], "memory": [], "disk": []}

def update_history(metrics):
    for key in metrics:
        history[key].append(metrics[key])
        if len(history[key]) > 50:
            history[key].pop(0)

def get_baseline():
    baseline = {}
    for key in history:
        if history[key]:
            baseline[key] = statistics.mean(history[key])
    return baseline
