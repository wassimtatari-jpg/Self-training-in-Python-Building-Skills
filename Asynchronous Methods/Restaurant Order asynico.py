import asyncio

async def prepar_food():
    print("Preparing food")
    await asyncio.sleep(3)
    print("Food is ready")
async def prepar_drink():
    print("Prepaing drink")
    await asyncio.sleep(1)
    print("Drink is ready")
async def main():
    await asyncio.gather(prepar_food(),prepar_drink())

asyncio.run(main())