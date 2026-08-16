"""
Optics Micro-Profiler — A micro-profiler for lens systems and ray tracing.

Main entry point for the profiler.
"""

import time
from typing import Dict, List

class Profiler:
    def __init__(self):
        self.stats: Dict[str, float] = {}
        self.start_time = time.time()

    def mark(self, name: str) -> None:
        """Mark a specific event in the profile."""
        if name not in self.stats:
            self.stats[name] = 0
        self.stats[name] += (time.time() - self.start_time)

    def report(self) -> str:
        """Generate a text report of the profiling results."""
        lines: List[str] = []
        for name, duration in sorted(self.stats.items()):
            lines.append(f"{name}: {duration:.6f} seconds")
        return "\n".join(lines)


def profile(func):
    def wrapper(*args, **kwargs):
        profiler = Profiler()
        result = func(*args, **kwargs)
        print(profiler.report())
        return result
    return wrapper


# Example usage:
@profile
def example_function():
    time.sleep(0.1)
    # Simulate some computation...
    time.sleep(0.2)

example_function()
