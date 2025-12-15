"""
Moduł zawierający dekoratory funkcyjne dla statystyk.
"""

import functools
from typing import Callable, Any
import statistics as stats


def with_mean_statistics(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Dekorator funkcyjny, który dodaje obliczenie średniej do metody display_statistics.
    """
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        # Wywołaj oryginalną metodę
        func(self, *args, **kwargs)
        # Dodaj średnią
        times = self.get_execution_times()
        if times:
            mean_time = stats.mean(times)
            print(f"Średni czas wykonania: {mean_time:.3f}s")
        else:
            print("Brak danych do obliczenia średniej.")
    return wrapper


def with_summary_statistics(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Dekorator funkcyjny, który dodaje podsumowanie do metody display_statistics.
    """
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        # Wywołaj oryginalną metodę
        func(self, *args, **kwargs)
        # Dodaj podsumowanie
        times = self.get_execution_times()
        if times:
            total_time = sum(times)
            count = len(times)
            min_time = min(times)
            max_time = max(times)
            print(f"Podsumowanie: {count} wykonań, całkowity czas: {total_time:.3f}s, min: {min_time:.3f}s, max: {max_time:.3f}s")
        else:
            print("Brak danych do podsumowania.")
    return wrapper