"""Shared Redis connection used by the cache and the durable store.

A single client is created at import time and degrades gracefully: if Redis is
unreachable the client is ``None`` and callers fall back to non-persistent
behaviour (the mock-database approach used in local/test runs).
"""
import logging

import redis

from .config import REDIS_URL

logger = logging.getLogger(__name__)


def _connect() -> redis.Redis | None:
    try:
        conn = redis.Redis.from_url(
            REDIS_URL, decode_responses=True, socket_connect_timeout=1
        )
        conn.ping()
        logger.info("Connected to Redis at %s", REDIS_URL)
        return conn
    except Exception as exc:  # noqa: BLE001 - degrade gracefully on any Redis error
        logger.warning("Redis unavailable (%s); caching + persistence disabled", exc)
        return None


client: redis.Redis | None = _connect()
