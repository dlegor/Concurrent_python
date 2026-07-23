import asyncio
async def responder():
    try:
        while True:
            # Execution pauses here and returns 'Ready'
            received = yield "Ready"
            print(f"Generator received: {received}")
    except asyncio.CancelledError:
        pass

async def main():
    gen = responder()

    # Initialize the generator (prime it)
    initial = await gen.asend(None)
    print(f"Initial status: {initial}")

    # Send a value
    next_status = await gen.asend("Hello Async!")
    print(f"Next status: {next_status}")

asyncio.run(main())
