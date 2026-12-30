import asyncio
async def job(n):
    print(f"Job {n} done")

async def main():
    await asyncio.gather(job(1),job(2),job(3))

asyncio.run(main())