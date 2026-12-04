import datetime

class Task:
    # This method is used when the cli.py retrieves data from tasks.json
    def __init__(self, id, description, status, created_at, updated_at):
        self.id = id
        self.description = description
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at

    # This method is used to create brand new tasks
    @classmethod
    def new_task(cls, id, description):
        status = 'todo'
        created_at = datetime.datetime.now().isoformat() # So is easier to save in JSON format
        return cls(id = id, description = description, status = status, created_at = created_at, updated_at = created_at)

    def __str__(self):
        return "ID: {}\nTask: {}\nStatus: {}\nCreated at: {}\nUpdated at: {}\n".format(self.id, self.description, self.status, self.created_at, self.updated_at)

    def update_description(self, new_description):
        self.description = new_description
        self.updated_at = datetime.datetime.now().isoformat() 

    def update_status(self, new_status):
        self.status = new_status
        self.updated_at = datetime.datetime.now().isoformat() 

    def to_dict(self):
        return dict(id = self.id, description = self.description, status = self.status, created_at = self.created_at, updated_at = self.updated_at)

    @classmethod
    def from_dict(cls, dict): # first argument: the class itself
        # TODO add exception handling for inexistent keys?
        return cls(id = dict['id'], description = dict['description'], status = dict['status'], created_at = dict['created_at'], updated_at = dict['updated_at'])


class Tracker:
    def __init__(self):
        self.tasks = []

    def add_task(self, description):
        if len(self.tasks) == 0:
            id = 1
        else:
            id = self.tasks[-1].id + 1
        task = Task.new_task(id, description)
        self.tasks.append(task)
        return task

    def add_from_data(self, task):
        self.tasks.append(task)

    def display(self, id):
        for task in self.tasks:
            if task.id == id:
                return task
        return 'Task with ID {} not found'.format(id) # TODO improve by implementing exception handling

    def update_description(self, id, new_description):
        for task in self.tasks: 
            if task.id == id:
                task.update_description(new_description)
                return task
        return None

    def update_status(self, id, status):
        for task in self.tasks:
            if task.id == id:
                task.update_status(status)
                return task
        return None

    def delete(self, id):
        for task in self.tasks:
            if task.id == id:
                self.tasks.remove(task)
                return id
        return None

    def list(self):
        return self.tasks

    def filter(self, filter):
        result = []
        for task in self.tasks:
            if task.status == filter:
                result.append(task)
        return result 

    def to_dicts(self):
        return [task.to_dict() for task in self.tasks]
    
    def from_dicts(self, data): 
        for item in data:
            self.add_from_data(Task.from_dict(item))
    

