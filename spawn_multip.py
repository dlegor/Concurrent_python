import multiprocessing
import os

def worker_task(name):
    """Function to be executed in the child process."""
    print(f"Child process ID: {os.getpid()}")
    print(f"Hello, {name}!")

if __name__ == "__main__":
    # Explicitly set the start method to 'spawn'
    multiprocessing.set_start_method('spawn', force=True)

    print(f"Main process ID: {os.getpid()}")

    # Create a Process object
    # target: function to run; args: arguments for the function
    p = multiprocessing.Process(target=worker_task, args=("Alice",))

    # Start the process (spawns the new interpreter)
    p.start()

    # Wait for the child process to finish
    p.join()

    print("Child process has finished execution.")
