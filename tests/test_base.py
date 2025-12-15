

from src.base.statistics_logger import (
    StatisticsLogger,
    ExecutionTimesBaseStatistics,
)


def test_execution_times_base_statistics() -> None:
    """Test podstawowej klasy ExecutionTimesBaseStatistics."""
    print("Test 1: ExecutionTimesBaseStatistics - podstawowa funkcjonalność")

    times = [1.0, 2.0, 3.0]
    logger = ExecutionTimesBaseStatistics(times)

    assert logger.get_execution_times() == times, (
        "get_execution_times() zwraca niepoprawne dane"
    )
    assert isinstance(logger, StatisticsLogger), (
        "Nie dziedziczy po StatisticsLogger"
    )

    print("✓ Test zakończony sukcesem")


def test_empty_list() -> None:
    """Test obsługi pustej listy."""
    print("Test 2: Obsługa pustej listy")

    empty_times: list[float] = []
    base = ExecutionTimesBaseStatistics(empty_times)

    assert base.get_execution_times() == [], "Nie obsługuje pustej listy"

    print("✓ Test zakończony sukcesem")


def test_single_value() -> None:
    """Test obsługi jednej wartości."""
    print("Test 3: Obsługa pojedynczej wartości")

    single_time = [5.0]
    base = ExecutionTimesBaseStatistics(single_time)

    result = base.get_execution_times()
    assert result == single_time, "Nie obsługuje pojedynczej wartości"

    print("✓ Test zakończony sukcesem")


def run_base_tests() -> None:
    """Uruchamia wszystkie testy dla klas bazowych."""
    print("\n" + "=" * 60)
    print("TESTY KLAS BAZOWYCH")
    print("=" * 60 + "\n")

    test_execution_times_base_statistics()
    test_empty_list()
    test_single_value()

    print("\n" + "=" * 60)
    print("TESTY KLAS BAZOWYCH ZAKOŃCZONE SUKCESEM!")
    print("=" * 60)


if __name__ == "__main__":
    run_base_tests()
