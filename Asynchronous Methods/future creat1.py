import asyncio

async def prepare_order(fut,delay):
    await asyncio.sleep(delay)
    fut.set_result("order is ready")
async def main():
    loop=asyncio._get_running_loop()
    fut=loop.create_future()
    asyncio.create_task(prepare_order(fut,3))
    result=await fut
    print(result)

asyncio.run(main())
