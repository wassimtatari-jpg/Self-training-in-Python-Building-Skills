import asyncio

async def process_data():
    await asyncio.sleep(3)
    print("Data process")
def callback(future):
    print("Processing completed")
async def main():
    task=asyncio.create_task(process_data())
    task.add_done_callback(callback)
    await task

asyncio.run(main())