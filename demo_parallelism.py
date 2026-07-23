from multiprocessing import Pool
import time

def heavy_calculation(number: int) -> int:
    print(f"Core processing number: {number}")
    # Simulated heavy math task
    count = 0
    for i in range(10_000_000):
        count += i
    return count

if __name__ == "__main__":
    numbers = [5, 10, 15, 20]

    start_time = time.time()

    # Pool automatically splits work across your available CPU cores
    with Pool() as pool:
        results = pool.map(heavy_calculation, numbers)

    end_time = time.time()
    print(f"\nAll calculations finished in: {end_time - start_time:.2f} seconds")
    print(f"Results: {results}")
