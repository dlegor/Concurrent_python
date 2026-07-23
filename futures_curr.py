import concurrent.futures
import math

def compute_heavy(n):
    return sum(math.isqrt(i) for i in range(n))

def main():
    numbers = [10_000_000, 15_000_000, 20_000_000]

    with concurrent.futures.ProcessPoolExecutor() as executor:
        # map() is a simpler way to apply a function to an iterable concurrently
        results = list(executor.map(compute_heavy, numbers))
        print(f"Computed results: {results}")

if __name__ == "__main__":
    main()
