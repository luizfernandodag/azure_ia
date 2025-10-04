import asyncio
import time

import aiohttp

URL = "https://httpbin.org/get"  # endpoint de teste
CONCURRENT_LIMIT = 10  # máximo de requests ao mesmo tempo

async def fetch(session, url, sem, idx):
    async with sem:  # controla concorrência
        async with session.get(url) as response:
            data = await response.json()
            print(f"Request {idx} done, status: {response.status}")
            return data

async def main():
    sem = asyncio.Semaphore(CONCURRENT_LIMIT)  # limita concorrência
    async with aiohttp.ClientSession() as session:
        tasks = [
            asyncio.create_task(fetch(session, URL, sem, i))
            for i in range(50)  # 50 requests
        ]
        results = await asyncio.gather(*tasks)
        return results

if __name__ == "__main__":
    start = time.time()
    asyncio.run(main())
    print(f"Took {time.time() - start:.2f} seconds")
