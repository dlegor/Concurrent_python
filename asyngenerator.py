import asyncio

async def async_generator(limit):
    """Yields numbers with a small delay between each."""
    for i in range(limit):
        await asyncio.sleep(1)  # Simulate an I/O task
        yield i

async def main():
    # Use 'async for' to consume the generator
    async for value in async_generator(5):
        print(f"Received: {value}")

if __name__ == "__main__":
    asyncio.run(main())
