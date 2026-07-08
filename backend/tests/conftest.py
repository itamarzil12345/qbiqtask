"""Test bootstrap: force Redis off so the suite is hermetic.

Persistence (:mod:`app.store`) and the cache both degrade gracefully when Redis
is unreachable. Pointing REDIS_URL at an unused port makes every test run fall
back to in-memory behaviour, independent of any Redis a developer has running
locally (and without leaking edits into it). Must run before app imports, which
read REDIS_URL at import time.
"""
import os

os.environ["REDIS_URL"] = "redis://127.0.0.1:6390/0"
