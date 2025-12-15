import statistics
from typing import List
from src.base.statistics_logger import StatisticsLogger


class StatisticsLoggerDecorator(StatisticsLogger):
    """Bazowa klasa dekoratora dla loggerów statystyk."""

    def __init__(self, logger: StatisticsLogger) -> None:
        """
        Args:
            logger: Dekorowany logger statystyk
        """
        self._logger: StatisticsLogger = logger

    def display_statistics(self) -> None:
        """Deleguje wyświetlanie statystyk do dekorowanego obiektu."""
        self._logger.display_statistics()

    def get_execution_times(self) -> List[float]:
        """
        Returns:
            Lista czasów wykonania
        """
        return self._logger.get_execution_times()


class WithMeanStatisticsLogger(StatisticsLoggerDecorator):
    """Dekorator dodający wyświetlanie średniej czasów wykonania."""

    def display_statistics(self) -> None:
        times = self.get_execution_times()
        if times:
            mean_value = statistics.mean(times)
            print(f"Mean: {mean_value:.3f}s")
            print("-" * 40)

        super().display_statistics()


class WithSummaryStatisticsLogger(StatisticsLoggerDecorator):
    """Dekorator dodający wyświetlanie statystyk podsumowujących."""

    def display_statistics(self) -> None:
        times = self.get_execution_times()
        if times:
            print("Summary Statistics:")
            print(f"  Count: {len(times)}")
            print(f"  Sum: {sum(times):.3f}s")
            print(f"  Min: {min(times):.3f}s")
            print(f"  Max: {max(times):.3f}s")
            print("-" * 40)

        super().display_statistics()
