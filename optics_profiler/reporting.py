def format_time(t):
    """Format time in seconds as a string."""
    if t < 1e-9:
        return f"{t * 1e12:.2f} ps"
    elif t < 1e-6:
        return f"{t * 1e9:.2f} ns"
    elif t < 1e-3:
        return f"{t * 1e6:.2f} us"
    else:
        return f"{t * 1e3:.2f} ms"

def format_percent(p):
    """Format percentage as a string."""
    return f"{p:.0f}%"

class Report:
    def __init__(self, name, times, counts):
        self.name = name
        self.times = times
        self.counts = counts

    def summary(self):
        total_time = sum(t * c for t, c in zip(self.times, self.counts))
        return (
            f"{self.name}:\n"
            f"  Total time: {format_time(total_time)}\n"
            f"  Average time: {format_time(sum(self.times) / len(self.times))}\n"
            f"  Count: {sum(self.counts)}\n"
        )

    def detail(self):
        return "\n".join(
            (
                f"{name}: {format_percent(count / sum(self.counts))} ({time * count:.2f} s)"
                for name, time, count in zip(self.name, self.times, self.counts)
            )
        )

def flame_report(name, times, counts):
    """Generate a flame-style report."""
    return (
        f"{name}\n"
        + Report(name, times, counts).summary()
        + "\n"  # Empty line for better readability
        + Report(name, times, counts).detail()
    )
