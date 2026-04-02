import threading

class Worker(threading.Thread):
    def __init__(self, queue, name):
        super().__init__(name=name)
        self.queue = queue

    def run(self):
        while True:
            task = self.queue.get_task()

            if task is None:  
                print(f"{self.name} stopping...")
                break

            task()