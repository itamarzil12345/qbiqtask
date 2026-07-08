"""Durable key/value persistence on Redis (no TTL), separate from the cache.

Admin product edits and filter settings are written here so they survive an app
restart or redeploy. Values live under a ``shop:store:`` namespace, distinct
from the ``shop:`` cache keys, so a cache flush never touches persisted data.

When Redis is unavailable the helpers no-op and callers fall back to their
in-memory defaults (the mock-database behaviour used in tests).
"""
import json
import logging
from typing import Any

from .config import CACHE_KEY_PREFIX
from .redis_client import client as _client

logger = logging.getLogger(__name__)

_PREFIX = f"{CACHE_KEY_PREFIX}:store:"


def load(key: str) -> Any | None:
    """Return a persisted JSON value, or None on miss / when Redis is down."""
    if _client is None:
        return None
    try:
        raw = _client.get(_PREFIX + key)
        return json.loads(raw) if raw else None
    except Exception as exc:  # noqa: BLE001
        logger.warning("Store read failed for %s: %s", key, exc)
        return None


def save(key: str, value: Any) -> None:
    """Persist a JSON-serialisable value with no expiry. No-op when Redis is down."""
    if _client is None:
        return
    try:
        _client.set(_PREFIX + key, json.dumps(value))
    except Exception as exc:  # noqa: BLE001
        logger.warning("Store write failed for %s: %s", key, exc)
