import multiprocessing

def worker(proc_num, shared_list, shared_dict):
    """Function to be run by child processes."""
    # Append to shared list
    shared_list.append(f"Process-{proc_num}")

    # Update shared dictionary
    shared_dict[proc_num] = f"Active"
    print(f"Worker {proc_num} has updated shared data.")

if __name__ == "__main__":
    # Create a Manager instance
    with multiprocessing.Manager() as manager:
        # Create shared objects using the manager
        shared_list = manager.list()
        shared_dict = manager.dict()

        processes = []

        # Start 4 processes
        for i in range(4):
            p = multiprocessing.Process(target=worker, args=(i, shared_list, shared_dict))
            processes.append(p)
            p.start()

        # Wait for all processes to finish
        for p in processes:
            p.join()

        # Display the results from the main process
        print("\nFinal Shared List:", shared_list)
        print("Final Shared Dictionary:", dict(shared_dict))
