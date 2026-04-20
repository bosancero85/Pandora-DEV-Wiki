import json
import os

FILE = "data.json"

def load():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_entry(category, entry):
    data = load()
    data.setdefault(category, []).append(entry)
    save(data)

def delete_entry(category, index):
    data = load()
    if category in data and len(data[category]) > index:
        data[category].pop(index)
        save(data)