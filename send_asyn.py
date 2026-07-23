import asyncio
import httpx  # Common third-party library for async HTTP

async def fetch_url(client, url):
    resp = await client.get(url)
    return resp.status_code

async def main():
    urls = ["https://google.com", "https://www.python.org"]
    async with httpx.AsyncClient() as client:
        tasks = [fetch_url(client, url) for url in urls]
        results = await asyncio.gather(*tasks)
        print(f"Status codes: {results}")

if __name__ == "__main__":
    asyncio.run(main())
