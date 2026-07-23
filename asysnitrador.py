import asyncio

class AsyncCounter:
    def __init__(self, limit):
        self.limit = limit
        self.count = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.count >= self.limit:
            # End the iteration
            raise StopAsyncIteration

        await asyncio.sleep(0.5)
        self.count += 1
        return self.count

async def main():
    async for num in AsyncCounter(3):
        print(f"Counter: {num}")

asyncio.run(main())
