import asyncio

async def process_order(fut,delay,order_valid):
    await asyncio.sleep(delay)
    if order_valid==True:
        fut.set_result("Order complete")
    if order_valid==False:
        fut.set_exception(ValueError("order failed"))
async def main():
    loop=asyncio.get_running_loop()
    fut=loop.create_future()
    asyncio.create_task(process_order(fut,4,order_valid=False))
    try:
        result=await fut
        print(result)
    except ValueError as e:
        print(f"Error:{e}")

asyncio.run(main())
    