import asyncio


async def download():
    await asyncio.sleep(2)
    print("Download finished")
def callback(future):
    print("task complete")
async def main():
    task=asyncio.create_task(download())
    task.add_done_callback(callback)
    await task

asyncio.run(main())