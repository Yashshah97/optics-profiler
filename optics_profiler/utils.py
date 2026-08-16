"""
Utility functions for the optics profiler.

This module contains various utility functions used throughout the profiler,
including formatting and string manipulation.
"""

def format_time_ns(time_ns: int) -> str:
    """
    Format time in nanoseconds as a human-readable string.

    Args:
        time_ns (int): Time in nanoseconds.

    Returns:
        str: Formatted time string, e.g. "123.45 ms".
    """
    if time_ns < 1e6:
        return f"{time_ns:.2f} ns"
    elif time_ns < 1e9:
        return f"{time_ns / 1e6:.2f} μs"
    else:
        return f"{time_ns / 1e9:.2f} ms"

def format_time(time: float) -> str:
    """
    Format time as a human-readable string.

    Args:
        time (float): Time in seconds or milliseconds.

    Returns:
        str: Formatted time string, e.g. "123.45 ms".
    """
    if time < 1e-3:
        return f"{time * 1e6:.2f} ns"
    elif time < 1:
        return f"{time * 1e3:.2f} μs"
    else:
        return f"{time:.2f} ms"

def format_memory(memory: int) -> str:
    """
    Format memory usage as a human-readable string.

    Args:
        memory (int): Memory usage in bytes.

    Returns:
        str: Formatted memory string, e.g. "123.45 MB".
    """
    if memory < 1e6:
        return f"{memory} B"
    elif memory < 1e9:
        return f"{memory / 1e6:.2f} MB"
    else:
        return f"{memory / 1e9:.2f} GB"

def format_percent(value: float) -> str:
    """
    Format a percentage as a human-readable string.

    Args:
        value (float): Percentage value, e.g. 0.12345.

    Returns:
        str: Formatted percent string, e.g. "12.34 %".
    """
    return f"{value * 100:.2f} %"
