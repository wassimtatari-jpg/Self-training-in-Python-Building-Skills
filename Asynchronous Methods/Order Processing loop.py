import asyncio
async def main():
    print("order recived")
    await asyncio.sleep(1)
    print("Cheking product availabity")
    await asyncio.sleep(2)
    print("Processing payment")
    await asyncio.sleep(1)
    print('Order completed successfully')

loop=asyncio.new_event_loop()

asyncio.set_event_loop(loop)

loop.run_until_complete(main())

loop.close()
    