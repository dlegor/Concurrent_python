import asyncio
import time

async def fetch_data(task_id: int, delay: int):
    print(f"Task {task_id}: Started downloading...")
    # Simulated network request (non-blocking wait)
    await asyncio.sleep(delay)  
    print(f"Task {task_id}: Finished downloading!")
    return f"Result {task_id}"

async def main():
    start_time = time.time()

    # Run 3 download tasks at the same time concurrently
    results = await asyncio.gather(
        fetch_data(1, 2),
        fetch_data(2, 3),
        fetch_data(3, 1)
    )

    end_time = time.time()
    print(f"\nAll tasks finished in: {end_time - start_time:.2f} seconds")
    print(f"Results: {results}")

# Run the async loop
if __name__ == "__main__":
    asyncio.run(main())
