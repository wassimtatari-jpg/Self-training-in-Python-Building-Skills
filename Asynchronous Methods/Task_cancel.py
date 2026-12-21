import asyncio

async def main():
    task=asyncio.create_task(asyncio.sleep(15))
    await asyncio.sleep(3)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("task cancell successfully")

asyncio.run(main())
