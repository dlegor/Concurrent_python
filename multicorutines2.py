import asyncio
import time

async def fetch_data(id, delay):
    print(f"Task {id}: Fetching data (takes {delay}s)...")
    await asyncio.sleep(delay)
    print(f"Task {id}: Data fetched.")
    return f"Result {id}"


async def main():
    async with asyncio.TaskGroup() as tg:
        # Create and schedule tasks
        task1 = tg.create_task(fetch_data(1, 1))
        task2 = tg.create_task(fetch_data(2, 2))
        task3= tg.create_task(fetch_data(3,5))

    # Execution only continues here after both tasks in the group finish
    print(f"Both tasks done: {task1.result()}, {task2.result()}")

if __name__ == "__main__":
    asyncio.run(main())


