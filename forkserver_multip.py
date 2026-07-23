import multiprocessing as mp
import os

def worker_task(data):
    """Simple task to run in a child process."""
    print(f"Child process ID: {os.getpid()} processing data: {data}")

if __name__ == '__main__':
    # Set the start method to 'forkserver'
    # This must be called before any multiprocessing objects are created.
    try:
        mp.set_start_method('forkserver')
    except RuntimeError:
        # Method already set (common in some IDEs or interactive shells)
        pass

    print(f"Parent process ID: {os.getpid()}")

    #  Create and start a process using the forkserver context
    process = mp.Process(target=worker_task, args=("Hello from Forkserver!",))
    process.start()

    #  Wait for the child to finish
    process.join()
