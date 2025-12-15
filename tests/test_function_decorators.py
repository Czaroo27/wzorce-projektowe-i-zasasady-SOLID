import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import statistics
from src.base.statistics_logger import ExecutionTimesBaseStatistics
from src.decorators.decorated_implementations import (
    ExecutionTimesWithMean,
    ExecutionTimesWithSummary,
    ExecutionTimesWithBoth
)


def test_function_decorator_mean() -> None:
    """Test dekoratora funkcyjnego dla średniej."""
    print("Test 1: Dekorator funkcyjny @with_mean_statistics")
    times = [1.0, 2.0, 3.0, 4.0, 5.0]
    
    mean_logger = ExecutionTimesWithMean(times)
    assert mean_logger.get_execution_times() == times, \
        "Dekorator średniej nie zachowuje danych"
    
    print("✓ Test zakończony sukcesem")


def test_function_decorator_summary() -> None:
    """Test dekoratora funkcyjnego dla podsumowania."""
    print("Test 2: Dekorator funkcyjny @with_summary_statistics")
    times = [1.0, 2.0, 3.0, 4.0, 5.0]
    
    summary_logger = ExecutionTimesWithSummary(times)
    assert summary_logger.get_execution_times() == times, \
        "Dekorator podsumowania nie zachowuje danych"
    
    print("✓ Test zakończony sukcesem")


def test_function_decorator_composition() -> None:
    """Test kompozycji dekoratorów funkcyjnych."""
    print("Test 3: Kompozycja dekoratorów funkcyjnych")
    times = [1.0, 2.0, 3.0, 4.0, 5.0]
    
    both_logger = ExecutionTimesWithBoth(times)
    assert both_logger.get_execution_times() == times, \
        "Kompozycja dekoratorów funkcyjnych nie zachowuje danych"
    
    print("✓ Test zakończony sukcesem")


def test_statistics_calculations() -> None:
    """Test poprawności obliczeń statystycznych."""
    print("Test 4: Poprawność obliczeń statystycznych")
    times = [1.0, 2.0, 3.0, 4.0, 5.0]
    
    expected_mean = 3.0
    expected_sum = 15.0
    expected_min = 1.0
    expected_max = 5.0
    expected_count = 5
    
    logger = ExecutionTimesBaseStatistics(times)
    result = logger.get_execution_times()
    
    assert statistics.mean(result) == expected_mean, \
        f"Średnia niepoprawna: {statistics.mean(result)} != {expected_mean}"
    assert sum(result) == expected_sum, \
        f"Suma niepoprawna: {sum(result)} != {expected_sum}"
    assert min(result) == expected_min, \
        f"Minimum niepoprawne: {min(result)} != {expected_min}"
    assert max(result) == expected_max, \
        f"Maksimum niepoprawne: {max(result)} != {expected_max}"
    assert len(result) == expected_count, \
        f"Liczba elementów niepoprawna: {len(result)} != {expected_count}"
    
    print("✓ Test zakończony sukcesem")


def run_function_decorator_tests() -> None:
    """Uruchamia wszystkie testy dla dekoratorów funkcyjnych."""
    print("\n" + "=" * 60)
    print("TESTY DEKORATORÓW FUNKCYJNYCH")
    print("=" * 60 + "\n")
    
    test_function_decorator_mean()
    test_function_decorator_summary()
    test_function_decorator_composition()
    test_statistics_calculations()
    
    print("\n" + "=" * 60)
    print("TESTY DEKORATORÓW FUNKCYJNYCH ZAKOŃCZONE SUKCESEM!")
    print("=" * 60)


if __name__ == "__main__":
    run_function_decorator_tests()