"""Persistent store for admin-configurable filter-visibility settings.

Choices are written through to Redis (:mod:`app.store`) so they survive a
restart or redeploy, and fall back to an in-memory default when Redis is down.
"""
from .. import store
from ..models import FilterSettings

# Durable-store key holding the serialized FilterSettings.
_KEY = "filter_settings"

_filters = FilterSettings()  # in-memory fallback when Redis is unavailable


def get_filters() -> FilterSettings:
    persisted = store.load(_KEY)
    if persisted is not None:
        return FilterSettings(**persisted)
    return _filters


def set_filters(new: FilterSettings) -> FilterSettings:
    global _filters
    _filters = new
    store.save(_KEY, new.model_dump())
    return _filters
