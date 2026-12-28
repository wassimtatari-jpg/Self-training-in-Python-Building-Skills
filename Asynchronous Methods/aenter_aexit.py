import asyncio

class DatabaseConnection:
    async def __aenter__(self):
        print("Database connected")
        return self
    async def __aexit__(self, exc_type, exc, tb):
        print("Databas disconceted")
async def main():
    async with DatabaseConnection():
         print("Fetching customer data")

asyncio.run(main())