import asyncio
async def exp():
    await asyncio.sleep(1)
    raise ValueError ("Invalid calculation")



async def calculate():
    task=asyncio.create_task(exp())
    try:
        await task
    except ValueError:
        result=task.exception()
        print(result)
    
asyncio.run(calculate())
