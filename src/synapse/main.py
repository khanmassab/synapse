from fastapi import FastAPI
import asyncio

from synapse.config.db import ping_db
from synapse.config.redis import ping_redis

app = FastAPI()
@app.get("/")
async def root():
    return {"message": "Hello, World!"}

@app.get("/health")
async def health_check():
    results = await asyncio.gather(ping_db(), ping_redis())
    return {"status": "healthy", "db": results[0], "redis": results[1]}