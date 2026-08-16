"""Demo for Optics Micro-Profiler."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import optics_profiler

print("Optics Micro-Profiler", "v" + optics_profiler.__version__)
print("modules:", [m for m in dir(optics_profiler) if not m.startswith('_')])
