from task_tracker.models import Task, Tracker
from task_tracker.storage import load_tasks, save_tasks_to_file
import argparse

# Handles user interation and manages in-memory data

def main():

    # Load tasks from storage.
    data = load_tasks() # list of task dictionaries, if exist

    tracker = Tracker()

    # Add tasks to Tracker
    if len(data) > 0:
        tracker.from_dicts(data)

    parser = create_parser()
    args = parser.parse_args()

    if args.command == 'list':
        if args.status == None:
            list_tasks(tracker)
        else:
            filter_tasks_by_status(tracker, args.status)

    if args.command == 'add':
        print(create_task(tracker, args.description))

    if args.command == 'delete':
        print(delete_task(tracker, args.id))

    if args.command == 'update':
        print(update_task_description(tracker, args.id, args.description))

    if args.command == 'mark-in-progress':
        print(update_task_status(tracker, args.id, 'in-progress'))

    if args.command == 'mark-done':
        print(update_task_status(tracker, args.id, 'done'))


def list_tasks(tracker):
    tasks = tracker.list()
    if len(tasks) == 0:
        print('You have no tasks')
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

def create_parser():
    parser = argparse.ArgumentParser(prog='Task Tracker CLI')
    
    subparsers = parser.add_subparsers(dest='command', required=True)

    # list
    list_parser = subparsers.add_parser('list', help='List all tasks')

    # filter
    list_parser.add_argument(
        'status',
        choices=['todo', 'in-progress', 'done'],
        nargs='?', # this makes this argument optional
        default=None,
        help='Filter tasks by status'
    )

    # add
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('description', help='Description of the task')

    # update
    update_description_parser = subparsers.add_parser('update', help='Update description of a task')
    update_description_parser.add_argument('id', type=int, help='Task ID')
    update_description_parser.add_argument('description', help='Description of the task')

    # update status: in progress
    in_progress_parser = subparsers.add_parser('mark-in-progress', help='Update status to -in progress-')
    in_progress_parser.add_argument('id', type=int, help='Task ID')

    # update status: to do
    done_parser = subparsers.add_parser('mark-done', help='Update status to -done-')
    done_parser.add_argument('id', type=int, help='Task ID')

    # delete
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('id', type=int, help='Task ID')

    return parser

    
    
        