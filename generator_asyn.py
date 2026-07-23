import asyncio

async def async_counter(n):
    """An async generator that yields numbers 0 to n-1 with a delay."""
    for i in range(n):
        await asyncio.sleep(0.5)  # Simulate a non-blocking I/O operation
        yield i

async def main():
    # To consume an async generator, use the 'async for' loop
    async for count in async_counter(5):
        print(f"Count: {count}")

if __name__ == "__main__":
    asyncio.run(main())
