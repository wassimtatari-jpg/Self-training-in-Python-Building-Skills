import asyncio

async def process_order(order_id):
    print("Process start")
    await asyncio.sleep(2)
    print(f"order id :{order_id}")
    return "Process completed"

async def main():
    task=asyncio.ensure_future(process_order(123))
    result=await task
    print(f"Result:{result}")
asyncio.run(main())