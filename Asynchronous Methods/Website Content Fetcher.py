import asyncio
import ssl
import certifi
import aiohttp

async def fetch_website(url):
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    async with aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=ssl_context)) as session:
        async with session.get(url) as response:
            return await response.text()
async def main():
    html=await fetch_website("https://example.com")
    print(html)

asyncio.run(main())