import asyncio

class Asyncefilemanager:
    async def __aenter__(self):
        print("File opened")
        return self
    async def __aexit__(self, exc_type, exc, tb):
        print("File closed")
async def main():
    async with Asyncefilemanager():
        print('Reading customer data')

asyncio.run(main())
