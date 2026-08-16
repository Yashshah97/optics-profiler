"""
Instrumentation module for Optics Micro-Profiler.

Provides a decorator to instrument lens system and ray tracing functions,
generating flame-style text reports.
"""

import time
from functools import wraps
from typing import Callable, Dict, List

def instrument(func: Callable) -> Callable:
    """
    Instrument a function with timing information.

    Args:
        func (Callable): The function to instrument.

    Returns:
        Callable: The instrumented function.
    """

    @wraps(func)
    def wrapper(*args: object, **kwargs: object) -> object:
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()

        # Generate a simple flame graph report
        report = f"Function '{func.__name__}' took {end_time - start_time:.2f} seconds"
        print(report)

        return result

    return wrapper


class Instrumentation:
    def __init__(self) -> None:
        """
        Initialize the instrumentation instance.
        """

        self.functions: Dict[str, List[float]] = {}

    def add_function(self, func_name: str) -> Callable:
        """
        Add a function to be instrumented.

        Args:
            func_name (str): The name of the function to instrument.

        Returns:
            Callable: A wrapper that instruments the original function.
        """

        def wrapper(func: Callable) -> Callable:
            @wraps(func)
            def inner(*args: object, **kwargs: object) -> object:
                start_time = time.time()
                result = func(*args, **kwargs)
                end_time = time.time()

                # Store the timing information
                if func_name not in self.functions:
                    self.functions[func_name] = []
                self.functions[func_name].append(end_time - start_time)

                return result

            return inner

        return wrapper


def get_instrumentation() -> Instrumentation:
    """
    Get an instance of the instrumentation class.

    Returns:
        Instrumentation: An instance of the instrumentation class.
    """

    return Instrumentation()
