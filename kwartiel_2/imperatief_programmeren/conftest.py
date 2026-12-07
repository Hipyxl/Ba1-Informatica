"""Make each lesson folder importable, so tests can do `from ackermann import ackermann`."""
import sys
from pathlib import Path

HERE = Path(__file__).parent

for tests_dir in HERE.rglob("tests"):
    if ".venv" in tests_dir.parts:
        continue
    lesson_dir = str(tests_dir.parent)
    if lesson_dir not in sys.path:
        sys.path.insert(0, lesson_dir)
