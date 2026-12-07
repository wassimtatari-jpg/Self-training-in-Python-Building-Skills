import asyncio

async def future_task():
    print('task start')
    await asyncio.sleep(3)
    print("task finish")
    return "result"
async def main():
    future=asyncio.ensure_future(future_task())
    result=await future
    print(f"Result:{result}")

asyncio.run(main())
