import asyncio
import aiofiles

async def save_log():
    async with aiofiles.open("study_log.txt",mode="w")as file:
        await file.write("Today i studied python\nI practiced asynchronous programming.\nI completed my coding exercise.")
async def show_log():
    async with aiofiles.open("study_log.txt",mode="r")as file:
        my_note=await file.read()
        print(my_note) 
async def main():
    await save_log()
    await show_log()

asyncio.run(main())      