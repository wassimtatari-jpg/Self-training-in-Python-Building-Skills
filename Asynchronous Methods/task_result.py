import asyncio

async def calculate():
    task=asyncio.create_task(asyncio.sleep(1,result=100))
    await task
    print(task.result())

asyncio.run(calculate())
