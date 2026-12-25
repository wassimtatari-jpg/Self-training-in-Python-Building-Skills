import asyncio

async def check_notfication(fut,delay):
    await asyncio.sleep(delay)
    fut.set_exception(ValueError("Notification failed"))
async def main():
    loop=asyncio.get_running_loop()
    fut=loop.create_future()
    asyncio.create_task(check_notfication(fut,4))
    try:
        result=await fut
    except ValueError as e:
        print(f"Error detected {e}")

asyncio.run(main())