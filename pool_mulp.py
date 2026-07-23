import multiprocessing

# 1. Define the worker function
def square_number(n):
    return n * n

if __name__ == "__main__":
    # 2. Define your data
    numbers = [1, 2, 3, 4, 5]

    # 3. Create a Pool of worker processes
    # If no number is specified, it defaults to the number of CPU cores
    with multiprocessing.Pool(processes=4) as pool:
        # 4. Use map to parallelize the task
        results = pool.map(square_number, numbers)

    print(results)  # Output: [1, 4, 9, 16, 25]
