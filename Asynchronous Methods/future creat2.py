import asyncio

async def send_netfication(fut,delay):
    await asyncio.sleep(delay)
    fut.set_result("Netfication sent succssfully")
async def main():
    loop=asyncio.get_running_loop()
    fut=loop.create_future()
    asyncio.create_task(send_netfication(fut,4))
    result= await fut
    print(result)

asyncio.run(main())