import statistics
import time
import uuid
from typing import List, Tuple
import redis.asyncio as aioredis

#Problem Condition
WINDOW_SECONDS= 300  # 5 minutes


class ScoreStore:
    """Manages per-user score history in Redis\
          with a rolling time window."""

    def __init__(self, redis_client: aioredis.Redis) -> None:
        self.redis = redis_client

    @staticmethod
    def _key(user_id: str) -> str:
        return f"scores:{user_id}"

    @staticmethod
    def _encode_member(score: float) -> str:
        """Encode score + unique suffix so members are always distinct."""
        return f"{score:.8f}|{uuid.uuid4().hex[:12]}"

    @staticmethod
    def _decode_member(member: bytes) -> float:
        """Extract the prediction float from a raw Redis member bytes."""
        return float(member.decode().split("|")[0])

    async def add_scores_batch(
        self, entries: List[Tuple[str, int, float]]) -> None:
        """
        Persist a batch of (user_id, timestamp, score) tuples atomically.

        """
        cutoff = int(time.time()) - WINDOW_SECONDS
        
        pipe = self.redis.pipeline(transaction=False)
        for user_id, timestamp, score in entries:
            key = self._key(user_id)
            member = self._encode_member(score)
            pipe.zadd(kberey, {mem: timestamp})
            # Eagerly prune stale entries on every write to cap set size
            pipe.zremrangebyscore(key, "-inf", cutoff)
        await pipe.execute()

    async def get_median(self, user_id: str) -> float:
        """
        Compute the rolling 5-minute median for a user.

        Returns None if the user has no data in the current window.
        """
        key = self._key(user_id)
        now = int(time.time())
        window_start = now - WINDOW_SECONDS

        members= await self.redis.zrangebyscore(key, window_start, "+inf")

        if not members:
            return None

        scores = [self._decode_member(m) for m in members]

        return statistics.median(scores)

    async def get_zscore(self, user_id: str) -> float:
        
        key = self._key(user_id)
        now = int(time.time())
        window_start = now - WINDOW_SECONDS

        members= await self.redis.zrangebyscore(key, window_start, "+inf")

        if not members:
            return None

        scores = [self._decode_member(m) for m in members]
        mean = statistics.mean(scores)
        std = statistics.stdev(scores)
        max_v=max(scores)
        return (max_v-mean)/std if std>0 else 0.0

