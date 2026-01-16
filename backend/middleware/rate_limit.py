from fastapi import Request, HTTPException
from collections import defaultdict
import time

# Simple In-Memory Rate Limiter (For Prototype/Demo purposes)
# In production, use Redis-based implementation (e.g., fastapi-limiter)

class InMemoryRateLimiter:
    def __init__(self, times: int, seconds: int):
        self.times = times
        self.seconds = seconds
        self.requests = defaultdict(list)

    async def __call__(self, request: Request):
        client_ip = request.client.host
        current_time = time.time()
        
        # Clean up old requests
        self.requests[client_ip] = [t for t in self.requests[client_ip] if current_time - t < self.seconds]
        
        if len(self.requests[client_ip]) >= self.times:
            raise HTTPException(status_code=429, detail="Too Many Requests. Rate limit exceeded.")
        
        self.requests[client_ip].append(current_time)

