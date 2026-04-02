
import tkinter as tk
import threading
import time
from threadpool import ThreadPool

class ThreadPoolUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Thread Pool Simulator")
        self.root.geometry("500x400")

        self.pool = ThreadPool(3)

        # Text box for output
        self.output_box = tk.Text(root, height=20, width=60)
        self.output_box.pack(pady=10)

        # Start button
        self.start_btn = tk.Button(root, text="Start Tasks", command=self.start_tasks)
        self.start_btn.pack(pady=5)

        # Stop button
        self.stop_btn = tk.Button(root, text="Shutdown", command=self.shutdown)
        self.stop_btn.pack(pady=5)

    def log(self, message):
        self.output_box.insert(tk.END, message + "\n")
        self.output_box.see(tk.END)

    def create_task(self, task_id):
        def task():
            start = time.time()
            thread_name = threading.current_thread().name

            self.log(f"[START] Task {task_id} by {thread_name}")
            time.sleep(1)

            end = time.time()
            self.log(f"[END] Task {task_id} in {end-start:.2f}s by {thread_name}")
        return task

    def start_tasks(self):
        for i in range(1, 11):
            self.pool.submit(self.create_task(i))

    def shutdown(self):
        self.pool.shutdown()
        self.log("Thread Pool Shut Down Successfully")

# Run UI
if __name__ == "__main__":
    root = tk.Tk()
    app = ThreadPoolUI(root)
    root.mainloop()