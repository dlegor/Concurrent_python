import asyncio

async def fetch_data(id, delay):
    print(f"Task {id}: Starting")
    await asyncio.sleep(delay)
    print(f"Task {id}: Done")
    return {"id": id}

async def main():
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(fetch_data(1, 2))
        task2 = tg.create_task(fetch_data(2, 1))
        task3 = tg.create_task(fetch_data(3, 3))

    # Results are available here once the TaskGroup block finishes
    print(task1.result())
    print(task2.result())
    print(task3.result())

asyncio.run(main())
