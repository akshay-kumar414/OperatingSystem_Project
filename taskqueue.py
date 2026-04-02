import threading

class TaskQueue:
    def __init__(self):
        self.queue = []
        self.lock = threading.Lock()
        self.condition = threading.Condition(self.lock)

    def add_task(self, task):
        with self.condition:
            self.queue.append(task)
            self.condition.notify()

    def get_task(self):
        with self.condition:
            while len(self.queue) == 0:
                self.condition.wait()
            return self.queue.pop(0)