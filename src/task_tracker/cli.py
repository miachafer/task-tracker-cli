from task_tracker.models import Task, Tracker

def main():

    tracker = Tracker()
    tracker.list()

    task1 = Task("first task")
    task2 = Task("do dishes")
    print(task1)
    tracker.add(task1)
    tracker.add(task2)
    tracker.list()

    