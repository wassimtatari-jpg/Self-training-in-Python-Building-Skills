import asyncio

async def devide():
    await asyncio.sleep(2)
    print(10/0)
async def main():
    task=asyncio.create_task(devide())
    try:
        await task
    except ZeroDivisionError:
        print(task.exception())

asyncio.run(main())
