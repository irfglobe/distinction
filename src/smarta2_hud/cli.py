from .monitor import summarise
from .hud import render

def status():
    metrics = {
        "daily_focus": 65.0,
        "rest_balance": 72.0,
        "active_tasks": 80.0,
    }
    print(render(summarise(metrics)))

if __name__ == "__main__":
    status()
