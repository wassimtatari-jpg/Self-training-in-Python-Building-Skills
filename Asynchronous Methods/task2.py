import asyncio

async def download(delay,file_name):
    await asyncio.sleep(delay)
    print(file_name)
async def main():
    task1=asyncio.create_task(download(1,"file1_txt"))
    task2=asyncio.create_task(download(2,'file2_txt'))
    await task1
    await task2
asyncio.run(main())