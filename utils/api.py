import io
import os
from typing import Any

import aiohttp

API_URL = "https://api.fuuka.gg"

class RateLimitError(Exception):
    pass

async def fetch_prev_data(code: str) -> Any :
    async with aiohttp.ClientSession(
        headers = {'X-API-Key': os.getenv("FUUKA_KEY", "no key")}
    ) as session:
        async with session.get(API_URL + f"/cards/{code}/preview-data") as res:
            if not res.ok:
                print("error", res.status)
                return None
            if res.status == 429:
                print(f"rate limit reached")
                raise RateLimitError()
            
            return await res.json()

async def fetch_frame_data() -> Any :
    async with aiohttp.ClientSession(
        headers = {'X-API-Key': os.getenv("FUUKA_KEY", "no key")}
    ) as session:
        async with session.get(API_URL + "/frames/catalog") as res:
            if not res.ok:
                print("error", res.status)
                return None
            if res.status == 429:
                print(f"rate limit reached")
                raise RateLimitError()
            
            return await res.json()

async def fetch_image(data) -> io.BytesIO | None:
    async with aiohttp.ClientSession(
        headers = {'X-API-Key': os.getenv("FUUKA_KEY", "no key")}
    ) as session:
        async with session.post(API_URL + "/cards/preview/image", json=data) as res:
            if res.status == 429:
                print(f"rate limit reached")
                raise RateLimitError()
            if not res.ok:
                print(f"error {res.status}")
                return None
    
            buffer = io.BytesIO(await res.read())
            return buffer