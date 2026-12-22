from concurrent.futures import ThreadPoolExecutor
from typing import Iterable, Callable


class ReviewExecutor:
    def __init__(self, max_workers: int = 4):
        self.executor = ThreadPoolExecutor(max_workers=max_workers)

    def submit(self, function: Callable, *args, **kwargs):
        return self.executor.submit(function, *args, **kwargs)

    def map(self, function: Callable, items: Iterable):
        return list(self.executor.map(function, items))

    def shutdown(self, wait: bool = True) -> None:
        self.executor.shutdown(wait=wait)
