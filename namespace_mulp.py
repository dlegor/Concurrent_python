
import multiprocessing

def worker(shared_ns):
    # Access and modify the shared namespace
    print(f"Child process sees: {shared_ns.message}")
    shared_ns.message = "Updated by the child process!"
    shared_ns.new_value = 42

if __name__ == "__main__":
    # Create a Manager to host the shared namespace
    with multiprocessing.Manager() as manager:
        # Initialize the shared Namespace
        ns = manager.Namespace()
        ns.message = "Hello from Parent!"

        # Create and start a child process
        p = multiprocessing.Process(target=worker, args=(ns,))
        p.start()
        p.join()  # Wait for child to finish

        # Parent sees the changes made by the child
        print(f"Parent now sees message: {ns.message}")
        print(f"Parent now sees new_value: {ns.new_value}")
