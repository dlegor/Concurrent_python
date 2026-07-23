import asyncio

async def say_hello(name, delay):
    await asyncio.sleep(delay)
    print(f"Hello, {name}!")
    return f"{name} done"

async def main():
    # Schedule two tasks to run concurrently
    task1 = asyncio.create_task(say_hello("Alice", 1))
    task2 = asyncio.create_task(say_hello("Bob", 2))
    task3 = asyncio.create_task(say_hello("Daniel ", 4))

    print("Tasks scheduled...")

    # Wait for tasks to finish and get their results
    res1 = await task1
    res2 = await task2
    res3 = await task3

    print(f"Results: {res1}, {res2},{res3}")

asyncio.run(main())
