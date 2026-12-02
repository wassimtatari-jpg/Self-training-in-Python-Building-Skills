#import this library to do misions and don wait every mision to complete
import asyncio

async def greeting():
    print("Hello mohamed wassim")
    await asyncio.sleep(2)
    print("Welcome to Python")
asyncio.run(greeting())

async def hello():
    print("hello")
    await asyncio.sleep(2)
    print("Welcome")
async def goodbye():
    print("bye")
    await asyncio.sleep(1)
    print('See you')
async def main():
    await asyncio.gather(hello(),goodbye())

asyncio.run(main())
    
