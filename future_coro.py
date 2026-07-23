import asyncio

async def set_after(fut, delay, value):
    print('--->',value)
    await asyncio.sleep(delay)
    # Manually set the result of the future
    fut.set_result(value)

async def main():
    loop = asyncio.get_running_loop()

    # Create an empty Future object
    fut = loop.create_future()
    fut2= loop.create_future()

    # Schedule a task that will eventually fulfill the future
    loop.create_task(set_after(fut, 1, "Future Result"))
    loop.create_task(set_after(fut2, 3, "Future Result...2"))

    print("Waiting for future...")
    # Await the future until its result is set
    result = await fut
    result2 = await fut2
    print(f"Got: {result}, {result2}")

asyncio.run(main())
