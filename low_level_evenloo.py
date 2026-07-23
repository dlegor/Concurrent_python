import asyncio

async def background_worker():
    while True:
        await asyncio.sleep(1)
        print("Worker pulse...")

# Get the event loop for the current thread
loop = asyncio.get_event_loop()

try:
    #  Schedule a coroutine to run
    asyncio.ensure_future(background_worker())

    #  Start the loop and run it forever
    print("Loop starting (Press Ctrl+C to stop)...")
    loop.run_forever()
except KeyboardInterrupt:
    pass
finally:
    #  Clean up and close the loop properly
    print("Closing loop...")
    loop.close()
