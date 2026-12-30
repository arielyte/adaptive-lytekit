"""Adapter for asynchronous renderer callbacks. The renderer supplies event times."""
from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Callbacks:
    heartbeat: Callable[[int, int], bool]
    failed: Callable[[int], bool]
    rendered: Callable[[int, str], bool]


class Dispatcher:
    def __init__(self, store, owner):
        self.store = store
        self.owner = owner
        self.active = {}

    def start(self, job, now, ttl):
        lease = self.store.claim(job, self.owner, now, ttl)
        if lease is None:
            return None
        self.active[job] = lease
        return Callbacks(
            lambda t, duration: self.store.renew(self.active[job], t, duration),
            lambda t: self.store.release(self.active[job], t),
            lambda t, output: self.store.finish(self.active[job], t, output),
        )
