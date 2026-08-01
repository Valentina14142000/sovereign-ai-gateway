import redis
import os

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

try:
    redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
except Exception:
    redis_client = None


class TenantRateLimiter:
    def __init__(self, max_requests_per_minute: int = 60, token_budget: int = 10000):
        self.max_requests = max_requests_per_minute
        self.default_budget = token_budget

    def check_rate_limit(self, tenant_id: str) -> bool:
        if not redis_client:
            return True  # Fallback pass if Redis is uninitialized
        
        key = f"rate_limit:{tenant_id}"
        current = redis_client.get(key)
        
        if current is None:
            redis_client.setex(key, 60, 1)
            return True
        elif int(current) < self.max_requests:
            redis_client.incr(key)
            return True
        return False
