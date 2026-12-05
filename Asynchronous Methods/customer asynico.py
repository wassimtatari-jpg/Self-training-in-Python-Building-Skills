import asyncio

async def order():
    print("customer placed an order")
    await asyncio.sleep(2)
    print("checking inventory")
    await asyncio.sleep(3)
    print("Preparing the order")
    await asyncio.sleep(1)
    print("Order is ready")

loop=asyncio.new_event_loop()
asyncio.set_event_loop(loop)
loop.run_until_complete(order())
loop.close()