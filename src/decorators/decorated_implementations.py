"""
Moduł zawierający implementacje klas wykorzystujących dekoratory funkcyjne.
"""

from src.base.statistics_logger import ExecutionTimesBaseStatistics
from src.decorators.function_decorators import (
    with_mean_statistics,
    with_summary_statistics,
)


class ExecutionTimesWithMean(ExecutionTimesBaseStatistics):
    """Klasa z dekoratorem funkcyjnym dla średniej."""

    @with_mean_statistics
    def display_statistics(self) -> None:
        """Wyświetla czasy wykonania z średnią."""
        super().display_statistics()


class ExecutionTimesWithSummary(ExecutionTimesBaseStatistics):
    """Klasa z dekoratorem funkcyjnym dla podsumowania."""

    @with_summary_statistics
    def display_statistics(self) -> None:
        """Wyświetla czasy wykonania z podsumowaniem."""
        super().display_statistics()


class ExecutionTimesWithBoth(ExecutionTimesBaseStatistics):
    """Klasa z oboma dekoratorami funkcyjnymi."""

    @with_summary_statistics
    @with_mean_statistics
    def display_statistics(self) -> None:
        """Wyświetla czasy wykonania z wszystkimi statystykami."""
        super().display_statistics()
