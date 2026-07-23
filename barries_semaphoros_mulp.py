
import multiprocessing
import time
import random

def worker(id, barrier, semaphore):
    # --- Using Semaphore ---
    # Only 2 workers can print their "Starting" message at a time
    with semaphore:
        print(f"Process {id} acquired semaphore and is preparing...")
        time.sleep(random.uniform(0.5, 1.5))

    print(f"Process {id} is waiting at the barrier.")

    # --- Using Barrier ---
    # All processes must reach this point before any can continue
    try:
        barrier.wait()
        print(f"Process {id} passed the barrier!")
    except multiprocessing.BrokenBarrierError:
        pass

if __name__ == "__main__":
    num_processes = 4
    # Barrier for 4 processes
    sync_point = multiprocessing.Barrier(num_processes)
    # Semaphore allowing only 2 processes at once
    limit = multiprocessing.Semaphore(2)

    processes = []
    for i in range(num_processes):
        p = multiprocessing.Process(target=worker, args=(i, sync_point, limit))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
