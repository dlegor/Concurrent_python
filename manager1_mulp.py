
import multiprocessing

def worker(proc_num, shared_list, shared_dict):
    """Function to update shared objects from a child process."""
    # Adding an item to the shared list
    shared_list.append(f"Process-{proc_num}")
    # Updating a key in the shared dictionary
    shared_dict[proc_num] = proc_num * proc_num
    print(f"Worker {proc_num} completed.")

if __name__ == "__main__":
    # Create the manager instance
    with multiprocessing.Manager() as manager:
        # Create shared objects using the manager
        shared_list = manager.list()
        shared_dict = manager.dict()

        processes = []
        for i in range(5):
            p = multiprocessing.Process(target=worker, args=(i, shared_list, shared_dict))
            processes.append(p)
            p.start()

        # Wait for all processes to finish
        for p in processes:
            p.join()

        # Print the final shared data
        print("\nFinal Shared List:", shared_list)
        print("Final Shared Dict:", shared_dict)
