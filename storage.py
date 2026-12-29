
import json
import os


# FUNCTION 1: LOAD PROGRESS
def load_progress(path="progress.json"):
    if not os.path.exists(path):
        return {}

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


# FUNCTION 2: SAVE PROGRESS
def save_progress(progress, path="progress.json"):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)
