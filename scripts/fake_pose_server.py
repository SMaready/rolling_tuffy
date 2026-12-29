#!/usr/bin/env python3

import asyncio
import websockets
import json
import time
import math

SEND_RATE_HZ = 30
SPEED_RAD_PER_SEC = 1
RADIUS_METERS = 2

async def client_handler(websocket):
    print("client connected")

    start_time = time.monotonic()

    try:
        while True:
            elapsed_time = time.monotonic() - start_time
            angle = elapsed_time * SPEED_RAD_PER_SEC

            pos_x = RADIUS_METERS * math.cos(angle)
            pos_y = RADIUS_METERS * math.sin(angle)

            message = {
                "type": "pose",
                "position": {
                    "x": pos_x,
                    "y": pos_y,
                    "z": 0
                },
                "orientation": {
                    "x": 0,
                    "y": 0,
                    "z": 0,
                    "w": 1
                },
                "timestamp": time.time()
            }

            json_message = json.dumps(message)
            await websocket.send(json_message)
            await asyncio.sleep(1 / SEND_RATE_HZ)
    except websockets.exceptions.ConnectionClosed:
        print("client disconnected")

async def main():
    async with websockets.serve(client_handler, "0.0.0.0", 9090):
        print("server started")
        await asyncio.Future()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nserver stopped")
