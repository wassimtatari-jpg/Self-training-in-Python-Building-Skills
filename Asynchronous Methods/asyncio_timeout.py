import asyncio

async def process_order(delay,category):
    await asyncio.sleep(delay)
    return category
async def main():
    task1=asyncio.create_task(process_order(2,"Electronics"))
    task2=asyncio.create_task(process_order(4,"Clothes"))
    task3=asyncio.create_task(process_order(6,"Forniture"))
    done,pending=await asyncio.wait([task1,task2,task3],timeout=4)
    for task in done:
        print(task.result())
asyncio.run(main())