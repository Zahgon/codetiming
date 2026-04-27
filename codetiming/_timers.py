"""Dictionary-like structure with information about timers."""

# Standard library imports
import collections
import math
import statistics
from typing import TYPE_CHECKING, Any, Callable, Dict, List

# Annotate generic UserDict
if TYPE_CHECKING:
    UserDict = collections.UserDict[str, float]  # pragma: no cover
else:
    UserDict = collections.UserDict


class Timers(UserDict):
    """Custom dictionary that stores information about timers."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """Add a private dictionary keeping track of all timings"""
        super().__init__(*args, **kwargs)
        self._timings: Dict[str, List[float]] = collections.defaultdict(list)

    def add(self, name: str, value: float) -> None:
        """Add a timing value to the given timer."""
        pass

    def clear(self) -> None:
        """Clear timers."""
        pass

    def __setitem__(self, name: str, value: float) -> None:
        """Disallow setting of timer values."""
        raise TypeError(
            f"{self.__class__.__name__!r} does not support item assignment. "
            "Use '.add()' to update values."
        )

    def apply(self, func: Callable[[List[float]], float], name: str) -> float:
        """Apply a function to the results of one named timer."""
        pass

    def count(self, name: str) -> float:
        """Number of timings."""
        pass

    def total(self, name: str) -> float:
        """Total time for timers."""
        pass

    def min(self, name: str) -> float:
        """Minimal value of timings."""
        pass

    def max(self, name: str) -> float:
        """Maximal value of timings."""
        pass

    def mean(self, name: str) -> float:
        """Mean value of timings."""
        pass

    def median(self, name: str) -> float:
        """Median value of timings."""
        pass

    def stdev(self, name: str) -> float:
        """Standard deviation of timings."""
        pass
