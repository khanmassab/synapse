from fastapi import FastAPI
from synapse.models.PullRequest import PullRequest
import asyncio

from synapse.config.db import ping_db
from synapse.config.redis import ping_redis

app = FastAPI()

@app.post("/pull_request")
async def pull_request(pr: PullRequest):
    return {
        "pull_request": pr,
        "meta_data": pr.model_extra
    }

@app.get("/")
async def root():
    return {"message": "Hello, World!"}

@app.get("/health")
async def health_check():
    results = await asyncio.gather(ping_db(), ping_redis())
    return {"status": "healthy", "db": results[0], "redis": results[1]}