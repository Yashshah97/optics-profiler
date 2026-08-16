"""
Optics Micro-Profiler core module.

Provides the main domain logic and public entry points for the micro-profiler.
"""

import time
from collections import defaultdict
from typing import Dict, List

class Profiler:
    """Micro-profiler for lens systems and ray tracing."""
    
    def __init__(self):
        self._start_times = {}
        self._end_times = {}

    def start(self, name: str) -> None:
        """Start a new timer with the given name."""
        self._start_times[name] = time.time()

    def end(self, name: str) -> None:
        """Stop a timer with the given name and record its duration."""
        if name not in self._end_times:
            raise ValueError(f"Timer '{name}' has not been started")
        
        self._end_times[name] = time.time()
        del self._start_times[name]

    def report(self) -> str:
        """Generate a flame-style text report of all recorded timers."""
        if not self._start_times and not self._end_times:
            return "No timers have been recorded."

        durations: Dict[str, float] = {}
        for name in set(list(self._start_times.keys()) + list(self._end_times.keys())):
            start_time = self._start_times.get(name)
            end_time = self._end_times.get(name)

            if start_time is not None and end_time is not None:
                durations[name] = end_time - start_time
            elif name in self._start_times:
                durations[name] = 0.0

        sorted_durations: List[tuple] = sorted(durations.items(), key=lambda x: x[1], reverse=True)

        report: str = "Optics Micro-Profiler Report\n"
        for i, (name, duration) in enumerate(sorted_durations):
            report += f"  {i+1} | {'-' * int(80 * duration / max(durations.values(), default=0))} | {name}: {duration:.2f}s\n"

        return report

def main() -> None:
    """Run the micro-profiler and print its report."""
    
    profiler = Profiler()
    profiler.start("example")
    time.sleep(1)
    profiler.end("example")

    print(profiler.report())

if __name__ == "__main__":
    main()
