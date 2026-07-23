import asyncio
import time

async def fetch_data(id, delay):
    print(f"Task {id}: Fetching data (takes {delay}s)...")
    await asyncio.sleep(delay)
    print(f"Task {id}: Data fetched.")
    return f"Result {id}"

async def main():
    start_time = time.perf_counter()

    # Schedule tasks to run concurrently 
    results = await asyncio.gather(*[
        fetch_data(1, 2),
        fetch_data(2, 1),
        fetch_data(3, 5)]
    )

    end_time = time.perf_counter()
    print(f"Finished in {end_time - start_time:.2f} seconds")
    print(f"Results: {results}")

if __name__ == "__main__":
    asyncio.run(main())
