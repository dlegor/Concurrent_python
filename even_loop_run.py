import asyncio

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    print(f"started at {asyncio.get_event_loop().time()}")

    # Run two tasks concurrently using a TaskGroup
    async with asyncio.TaskGroup() as tg:
        tg.create_task(say_after(1, 'hello'))
        tg.create_task(say_after(2, 'world'))
        tg.create_task(say_after(5,'OKOKOKOKO'))

    print(f"finished at {asyncio.get_event_loop().time()}")

if __name__ == "__main__":
    # Standard way to run the top-level entry point
    asyncio.run(main())
