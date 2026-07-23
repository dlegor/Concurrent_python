import multiprocessing
import time
import random

def worker_task(task_id, shared_dict, lock):
    """Simulates a heavy CPU task that updates a shared state."""
    print(f"Process {task_id} starting...")

    # Simulate work
    time.sleep(random.uniform(1, 5))
    result = task_id * 100

    # Use a lock to ensure thread-safe updates to the shared manager
    with lock:
        shared_dict[task_id] = result
        print(f"Process {task_id} saved result: {result}")

if __name__ == '__main__':
    # Managers allow sharing complex data like dicts/lists
    with multiprocessing.Manager() as manager:
        shared_results = manager.dict()
        lock = manager.Lock()

        # Use a Pool to manage worker processes based on CPU count
        num_cores = multiprocessing.cpu_count()
        print("num_cores",num_cores)
        with multiprocessing.Pool(processes=num_cores) as pool:
            # apply_async runs tasks in the background without blocking
            tasks = [
                pool.apply_async(worker_task, (i, shared_results, lock)) 
                for i in range(5)
            ]

            # Wait for all async tasks to complete
            for t in tasks:
                t.get()

        print("\nFinal Shared Results:", dict(shared_results))
