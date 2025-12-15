SRC_BASE_STATISTICS_LOGGER = ''

from abc import ABC, abstractmethod
from typing import List


class StatisticsLogger(ABC):

    @abstractmethod
    def display_statistics(self) -> None:
        pass

    @abstractmethod
    def get_execution_times(self) -> List[float]:
        pass


class ExecutionTimesBaseStatistics(StatisticsLogger):

    def __init__(self, execution_times: List[float]) -> None:
        """
        Args:
            execution_times: List of execution times in seconds.
        """
        self._execution_times: List[float] = execution_times

    def display_statistics(self) -> None:
        print("Execution times:")
        for i, time in enumerate(self._execution_times, 1):
            print(f"  {i}. {time:.3f}s")

    def get_execution_times(self) -> List[float]:
        """
        Returns:
            List of execution times.
        """
        return self._execution_times
