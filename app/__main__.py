import asyncio
from .runtime import NovaWave

async def main():
    app = NovaWave()
    await app.start()
    await app.idle()

if __name__ == "__main__":
    asyncio.run(main())
