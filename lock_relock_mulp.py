
import multiprocessing
import time

# Function using a standard Lock
def work_with_lock(lock, shared_val):
    with lock:  # Automatically acquires and releases the lock
        print(f"Process {multiprocessing.current_process().name} modifying value...")
        temp = shared_val.value
        time.sleep(0.1) # Simulate work
        shared_val.value = temp + 1

# Functions demonstrating RLock (Reentrant Lock)
def task_one(rlock):
    with rlock:
        print("Task One acquired RLock")
        task_two(rlock)  # Calling another function that also acquires the same RLock
    print("Task One released RLock")

def task_two(rlock):
    with rlock:  # This would DEADLOCK with a normal Lock
        print("Task Two acquired RLock (Reentrancy works!)")

if __name__ == '__main__':
    # Shared memory value and standard Lock
    shared_counter = multiprocessing.Value('i', 0)
    std_lock = multiprocessing.Lock()

    # 1. Demonstrate standard Lock with multiple processes
    processes = [multiprocessing.Process(target=work_with_lock, args=(std_lock, shared_counter)) for _ in range(3)]

    for p in processes: p.start()
    for p in processes: p.join()
    print(f"Final Counter Value: {shared_counter.value}")

    # 2. Demonstrate RLock (Reentrant Lock)
    re_lock = multiprocessing.RLock()
    p_reentrant = multiprocessing.Process(target=task_one, args=(re_lock,))
    p_reentrant.start()
    p_reentrant.join()
