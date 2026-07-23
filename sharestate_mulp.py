
import multiprocessing

def update_shared_data(shared_val, shared_arr, lock):
    # Acquire lock to ensure only one process updates at a time
    with lock:
        shared_val.value += 1
        for i in range(len(shared_arr)):
            shared_arr[i] *= 2

if __name__ == '__main__':
    # 'i' for signed integer, 'd' for double-precision float
    val = multiprocessing.Value('i', 10)
    arr = multiprocessing.Array('d', [1.0, 2.0, 3.0])
    lock = multiprocessing.Lock()

    # Create processes
    p1 = multiprocessing.Process(target=update_shared_data, args=(val, arr, lock))
    p2 = multiprocessing.Process(target=update_shared_data, args=(val, arr, lock))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print(f"Final Value: {val.value}")      # Expected: 12
    print(f"Final Array: {arr[:]}")         # Expected: [4.0, 8.0, 12.0]
