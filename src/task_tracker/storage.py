import json
from pathlib import Path

file_path = Path('tasks.json')

def load_tasks(): # cli.py will call this    

    if not file_path.exists():
        with open(file_path, 'w') as file:
            json.dump([], file) # writes [] in the json file

    with open(file_path, 'r') as file:
        tasks = json.load(file) # retrieves tasks from the json file to Python list

    return tasks

def save_tasks_to_file(tasks):
    with open(file_path, 'w') as file:
        json.dump(tasks, file, indent=4)
