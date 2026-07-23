import multiprocessing
import os

def worker_task(data):
    """Function to be executed by the child process."""
    print(f"Child Process (PID: {os.getpid()}) received data: {data}")
    # Modifications here do NOT affect the parent process
    data.append("Modified by Child")
    print(f"Child's local data: {data}")

if __name__ == "__main__":
    # Explicitly set the start method to 'fork' (Unix only)
    try:
        multiprocessing.set_start_method('fork')
    except RuntimeError:
        # Method might already be set
        pass

    shared_list = ["Initial Data"]

    # Create the process
    p = multiprocessing.Process(target=worker_task, args=(shared_list,))

    print(f"Parent Process (PID: {os.getpid()}) starting child...")
    p.start()
    p.join()  # Wait for the child to finish

    print(f"Parent Process data after child finishes: {shared_list}")
