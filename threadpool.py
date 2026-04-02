from worker import Worker
from taskqueue import TaskQueue

class ThreadPool:
    def __init__(self, num_threads):
        self.queue = TaskQueue()
        self.workers = []

        for i in range(num_threads):
            worker = Worker(self.queue, name=f"Worker-{i+1}")
            worker.start()
            self.workers.append(worker)

    def submit(self, task):
        self.queue.add_task(task)

    def shutdown(self):
        # send stop signal
        for _ in self.workers:
            self.queue.add_task(None)

        # wait for threads to finish
        for worker in self.workers:
            worker.join()