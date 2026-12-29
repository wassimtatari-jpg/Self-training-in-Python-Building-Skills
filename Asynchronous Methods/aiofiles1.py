import asyncio
import aiofiles

async def write_text():
   async with aiofiles.open("note.txt",mode="w") as file:
      await file.write("iam wassim\nilove python\nstudy everyday with chat gpt")
async def read_text():
   async with aiofiles.open("note.txt",mode="r")as file:
        new=await file.read()
        print(new)
async def main():
   await  write_text()
   await  read_text()
   

asyncio.run(main())

