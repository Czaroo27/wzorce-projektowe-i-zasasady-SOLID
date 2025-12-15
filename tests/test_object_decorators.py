

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from typing import List
from src.base.statistics_logger import (
    StatisticsLogger,
    ExecutionTimesBaseStatistics
)
from src.decorators.object_decorators import (
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger
)


def test_with_mean_statistics_logger() -> None:
    """Test dekoratora WithMeanStatisticsLogger."""
    print("Test 1: WithMeanStatisticsLogger - dekorator obiektowy")
    times = [1.0, 2.0, 3.0, 4.0, 5.0]
    base = ExecutionTimesBaseStatistics(times)
    decorated = WithMeanStatisticsLogger(base)
    
    assert decorated.get_execution_times() == times, \
        "get_execution_times() zwraca niepoprawne dane"
    assert isinstance(decorated, StatisticsLogger), \
        "Nie dziedziczy po StatisticsLogger"
    print("✓ Test zakończony sukcesem")


def test_with_summary_statistics_logger() -> None:
    """Test dekoratora WithSummaryStatisticsLogger."""
    print("Test 2: WithSummaryStatisticsLogger - dekorator obiektowy")
    times = [1.0, 2.0, 3.0, 4.0, 5.0]
    base = ExecutionTimesBaseStatistics(times)
    decorated = WithSummaryStatisticsLogger(base)
    
    assert decorated.get_execution_times() == times, \
        "get_execution_times() zwraca niepoprawne dane"
    assert isinstance(decorated, StatisticsLogger), \
        "Nie dziedziczy po StatisticsLogger"
    print("✓ Test zakończony sukcesem")


def test_decorator_composition() -> None:
    """Test kompozycji dekoratorów obiektowych."""
    print("Test 3: Kompozycja dekoratorów obiektowych")
    times = [1.0, 2.0, 3.0]
    base = ExecutionTimesBaseStatistics(times)
    decorated = WithSummaryStatisticsLogger(WithMeanStatisticsLogger(base))
    
    assert decorated.get_execution_times() == times, \
        "Kompozycja dekoratorów nie zachowuje danych"
    print("✓ Test zakończony sukcesem")


def test_empty_list_with_decorators() -> None:
    """Test obsługi pustej listy przez dekoratory."""
    print("Test 4: Obsługa pustej listy przez dekoratory")
    empty_times: List[float] = []
    
    base = ExecutionTimesBaseStatistics(empty_times)
    decorated_mean = WithMeanStatisticsLogger(base)
    assert decorated_mean.get_execution_times() == [], \
        "Dekorator średniej nie obsługuje pustej listy"
    
    decorated_summary = WithSummaryStatisticsLogger(base)
    assert decorated_summary.get_execution_times() == [], \
        "Dekorator podsumowania nie obsługuje pustej listy"
    
    print("✓ Test zakończony sukcesem")


def run_object_decorator_tests() -> None:
    """Uruchamia wszystkie testy dla dekoratorów obiektowych."""
    print("\n" + "=" * 60)
    print("TESTY DEKORATORÓW OBIEKTOWYCH")
    print("=" * 60 + "\n")
    
    test_with_mean_statistics_logger()
    test_with_summary_statistics_logger()
    test_decorator_composition()
    test_empty_list_with_decorators()
    
    print("\n" + "=" * 60)
    print("TESTY DEKORATORÓW OBIEKTOWYCH ZAKOŃCZONE SUKCESEM!")
    print("=" * 60)


if __name__ == "__main__":
    run_object_decorator_tests()
