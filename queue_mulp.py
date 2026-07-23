import multiprocessing

def worker(q):
    # Retrieve data from the queue
    item = q.get()
    print(f"Worker received: {item}")
    # Put a result back
    q.put(f"Processed {item}")

if __name__ == "__main__":
    queue = multiprocessing.Queue()
    p = multiprocessing.Process(target=worker, args=(queue,))

    queue.put("Task 1")
    p.start()

    print(f"Main received: {queue.get()}")
    p.join()
