import asyncio
import websockets

async def test():

    uri = "ws://127.0.0.1:8000/audio"

    async with websockets.connect(uri) as websocket:

        print("Connected to audio websocket")

        while True:
            await asyncio.sleep(1)

asyncio.run(test())
