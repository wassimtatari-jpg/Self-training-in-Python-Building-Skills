import asyncio

async def download_report(delay,name):
    await asyncio.sleep(delay)
    return name
async def main():
    task1=asyncio.create_task(download_report(1,"Tangier"))
    task2=asyncio.create_task(download_report(2,"casablanca"))
    task3=asyncio.create_task(download_report(5,"rabat"))
    done,pending=await asyncio.wait([task1,task2,task3],timeout=3)
    for task in done:
        print(task.result())
asyncio.run(main())
