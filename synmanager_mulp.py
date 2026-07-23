import multiprocessing

def worker(shared_dict, key, value):
    # This worker process updates the shared dictionary
    shared_dict[key] = value
    print(f"Worker set {key} to {value}")

if __name__ == "__main__":
    # Create a SyncManager instance
    with multiprocessing.Manager() as manager:
        # Create a shared dictionary through the manager
        shared_data = manager.dict()

        # Initialize some processes
        processes = []
        for i in range(3):
            p = multiprocessing.Process(target=worker, args=(shared_data, f"key_{i}", i))
            processes.append(p)
            p.start()

        # Wait for all processes to finish
        for p in processes:
            p.join()

        # The main process can now see all updates
        print("Final shared dictionary:", shared_data)
