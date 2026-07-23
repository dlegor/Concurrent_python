import asyncio

async def phase1():
    print("Phase 1: Starting...")
    await asyncio.sleep(1)  # Simulate I/O work
    print("Phase 1: Complete.")
    return "Data from Phase 1"

async def phase2(arg):
    print(f"Phase 2: Processing '{arg}'...")
    await asyncio.sleep(1)
    print("Phase 2: Complete.")
    return f"Result based on {arg}"

async def main():
    print("Starting chain...")
    # The chain happens here: main awaits phase1, then phase2
    result1 = await phase1()
    result2 = await phase2(result1)
    print(f"Final output: {result2}")

if __name__ == "__main__":
    asyncio.run(main())
