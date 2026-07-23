import asyncio

async def async_data_stream(limit):
    """An asynchronous generator that simulates fetching data."""
    for i in range(1, limit + 1):
        # Simulate an I/O-bound task (e.g., fetching from a DB)
        await asyncio.sleep(1) 
        yield f"Data piece {i}"

async def main():
    print("Starting stream...")
    # 'async for' is required to iterate over async generators
    async for item in async_data_stream(3):
        print(f"Received: {item}")
    print("Stream finished.")

if __name__ == "__main__":
    asyncio.run(main())
