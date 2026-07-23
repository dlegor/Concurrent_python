import asyncio

# Define a coroutine using 'async def'
async def say_hello():
    print("Hello...")
    # 'await' pauses execution to let other things happen
    await asyncio.sleep(1) 
    print("...World!")

# Run the entry point coroutine
if __name__ == "__main__":
    asyncio.run(say_hello())
