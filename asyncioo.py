import asyncio

async def display():
    for i in range(1,6):
        print(i)
    await asyncio.sleep(1)

asyncio.run(display())        