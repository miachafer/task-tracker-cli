from task_tracker.models import Task, Tracker
from task_tracker.storage import load_tasks, save_tasks_to_file

# Handles user interation and manages in-memory data

def main():

    # Load tasks from storage.
    data = load_tasks() # list of task dictionaries, if exist

    tracker = Tracker()

    # Add tasks to Tracker
    if len(data) > 0:
        tracker.from_dicts(data)

    print(delete_task(tracker, 1))

def list_tasks(tracker):
    tasks = tracker.list()
    if len(tasks) == 0:
         return 'You have no tasks'
    for task in tasks:
         print(task)

def create_task(tracker, task_description):
    task = tracker.add_task(task_description)
    save_tasks_to_file(tracker.to_dicts())
    return 'Task added successfully (ID: {})'.format(task.id)  

def update_task_description(tracker, id, new_description):
    task = tracker.update_description(id, new_description)
    if task is not None:
        save_tasks_to_file(tracker.to_dicts())
        return 'Task updated' # TODO improve this message
    return 'Task with ID: {} not found'.format(id)

def update_task_status(tracker, id, new_status):
    task = tracker.update_status(id, new_status)
    if task is not None:
        save_tasks_to_file(tracker.to_dicts())
        return 'Task updated'
    return 'Task with ID: {} not found'.format(id)
    
def delete_task(tracker, id):
    task_id = tracker.delete(id)
    if task_id is not None:
        save_tasks_to_file(tracker.to_dicts())
        return 'Task deleted'
    return 'Task with ID: {} not found'.format(id)

def filter_tasks_by_status(tracker, filter):
    result = tracker.filter(filter)
    if len(result) == 0:
        return 'No tasks with status {} found'.format(filter)
    print('\n')
    for task in result:
        print(task)
