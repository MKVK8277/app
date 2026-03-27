import json
from datetime import datetime
import random

DB_FILE = "database.json"

def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)

def simulate_price():
    return random.randint(350, 500)

def run():
    db = load_db()
    key = "FreshBus_05:35"

    entry = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "price": simulate_price()
    }

    if key not in db:
        db[key] = []

    db[key].append(entry)
    save_db(db)

if __name__ == "__main__":
    run()
