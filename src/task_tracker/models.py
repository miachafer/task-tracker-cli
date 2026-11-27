import datetime

class Task:
    def __init__(self, task_description):
        self.id = None
        self.description = task_description
        self.status = 'todo'
        self.created_at = datetime.datetime.now()
        self.updated_at = datetime.datetime.now()

    def __str__(self):
        return "ID: {}\nTask: {}\nStatus: {}\nCreated at: {}".format(self.id, self.description, self.status, self.created_at)


class Tracker:
    def __init__(self):
        self.tasks = []

    def add (self, task):
        if len(self.tasks) == 0:
            task.id = 1
        else:
            task.id = self.tasks[-1].id + 1
        self.tasks.append(task)

    def display(self, id):
        # show a specific task
        pass

    def update(self, id, new_description):
        pass

    def update_status(self, id, status):
        pass

    def delete(self, id):
        pass

    def list(self):
        if len(self.tasks) == 0:
            print('You have no tasks.')
        for task in self.tasks:
            print(task)

    def filter(self, filter):
        pass

