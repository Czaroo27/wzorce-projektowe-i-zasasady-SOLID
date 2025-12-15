from src.base.statistics_logger import ExecutionTimesBaseStatistics
from src.decorators.object_decorators import (
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger
)
from src.decorators.decorated_implementations import (
    ExecutionTimesWithMean,
    ExecutionTimesWithSummary,
    ExecutionTimesWithBoth
)


def demonstrate_object_decorators() -> None:
    """Demonstracja użycia dekoratorów obiektowych."""
    print("=" * 60)
    print("DEKORATORY OBIEKTOWE")
    print("=" * 60)
    
    times = [1.234, 2.567, 0.891, 3.456, 1.789]
    
    # Podstawowy logger
    print("\\n1. Podstawowy logger:")
    print("-" * 60)
    base_logger = ExecutionTimesBaseStatistics(times)
    base_logger.display_statistics()
    
    # Logger z średnią
    print("\\n2. Logger z średnią:")
    print("-" * 60)
    mean_logger = WithMeanStatisticsLogger(base_logger)
    mean_logger.display_statistics()
    
    # Logger z podsumowaniem
    print("\\n3. Logger z podsumowaniem:")
    print("-" * 60)
    summary_logger = WithSummaryStatisticsLogger(
        ExecutionTimesBaseStatistics(times)
    )
    summary_logger.display_statistics()
    
    # Logger z oboma dekoratorami (kompozycja)
    print("\\n4. Logger z oboma dekoratorami:")
    print("-" * 60)
    combined_logger = WithSummaryStatisticsLogger(
        WithMeanStatisticsLogger(
            ExecutionTimesBaseStatistics(times)
        )
    )
    combined_logger.display_statistics()


def demonstrate_function_decorators() -> None:
    """Demonstracja użycia dekoratorów funkcyjnych."""
    print("\\n" + "=" * 60)
    print("DEKORATORY FUNKCYJNE")
    print("=" * 60)
    
    times = [1.234, 2.567, 0.891, 3.456, 1.789]
    
    # Logger z dekoratorem średniej
    print("\\n1. Logger z dekoratorem średniej:")
    print("-" * 60)
    mean_logger = ExecutionTimesWithMean(times)
    mean_logger.display_statistics()
    
    # Logger z dekoratorem podsumowania
    print("\\n2. Logger z dekoratorem podsumowania:")
    print("-" * 60)
    summary_logger = ExecutionTimesWithSummary(times)
    summary_logger.display_statistics()
    
    # Logger z oboma dekoratorami
    print("\\n3. Logger z oboma dekoratorami:")
    print("-" * 60)
    both_logger = ExecutionTimesWithBoth(times)
    both_logger.display_statistics()


def demonstrate_edge_cases() -> None:
    """Demonstracja przypadków brzegowych."""
    print("\\n" + "=" * 60)
    print("PRZYPADKI BRZEGOWE")
    print("=" * 60)
    
    # Pusta lista
    print("\\n1. Pusta lista czasów:")
    print("-" * 60)
    empty_logger = WithMeanStatisticsLogger(
        ExecutionTimesBaseStatistics([])
    )
    empty_logger.display_statistics()
    
    # Jeden element
    print("\\n2. Jeden element:")
    print("-" * 60)
    single_logger = WithSummaryStatisticsLogger(
        ExecutionTimesBaseStatistics([5.678])
    )
    single_logger.display_statistics()
    
    # Wszystkie wartości identyczne
    print("\\n3. Wszystkie wartości identyczne:")
    print("-" * 60)
    identical_logger = ExecutionTimesWithBoth([2.5, 2.5, 2.5, 2.5])
    identical_logger.display_statistics()


def run_all_demos() -> None:
    """Uruchamia wszystkie demonstracje."""
    demonstrate_object_decorators()
    demonstrate_function_decorators()
    demonstrate_edge_cases()


if __name__ == "__main__":
    run_all_demos()