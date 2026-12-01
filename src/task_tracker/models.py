import datetime

class Task:
    def __init__(self, task_description):
        self.id = None
        self.description = task_description
        self.status = 'todo'
        self.created_at = datetime.datetime.now()
        self.updated_at = datetime.datetime.now()

    def __str__(self):
        return "ID: {}\nTask: {}\nStatus: {}\nCreated at: {}\nUpdated at: {}\n".format(self.id, self.description, self.status, self.created_at, self.updated_at)

    def update_description(self, new_description):
        self.description = new_description
        self.updated_at = datetime.datetime.now()

    def update_status(self, new_status):
        self.status = new_status
        self.updated_at = datetime.datetime.now()

    def convert_to_json(self):
        # TODO implement conversion to json
        pass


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
        for task in self.tasks:
            if task.id == id:
                return task
        return 'Task with ID {} not found'.format(id) # TODO improve by implementing exception handling

    def update_description(self, id, new_description):
        for task in self.tasks: # TODO this consultating by id is repetitive
            if task.id == id:
                task.update_description(new_description)
                return 'Task with ID {} updated: {}'.format(id, new_description)
        return 'Task with ID {} not found'.format(id)

    def update_status(self, id, status):
        for task in self.tasks:
            if task.id == id:
                task.update_status(status)
                return 'Task with ID {} new status: {}'.format(id, status)
        return 'Task with ID {} not found'.format(id)

    def delete(self, id):
        for task in self.tasks:
            if task.id == id:
                self.tasks.remove(task)
                return 'Task with ID {} removed'.format(id)
        return 'Task with ID {} not found'.format(id)

    def list(self):
        if len(self.tasks) == 0:
            return 'You have no tasks.'
        for task in self.tasks:
            print(task) # TODO improve this

    def filter(self, filter):
        pass

