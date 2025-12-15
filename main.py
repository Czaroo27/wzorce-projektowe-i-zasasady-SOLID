
from tests.test_base import run_base_tests
from tests.test_object_decorators import run_object_decorator_tests
from tests.test_function_decorators import run_function_decorator_tests
from example.client_demo import run_all_demos


def main() -> None:
    """Główna funkcja programu."""
    print("\\n" + "=" * 60)
    print("STATISTICS LOGGER - SYSTEM TESTÓW I DEMONSTRACJI")
    print("=" * 60)
    
    # Uruchom wszystkie testy
    run_base_tests()
    run_object_decorator_tests()
    run_function_decorator_tests()
    
    print("\\n" + "=" * 60)
    print("WSZYSTKIE TESTY ZAKOŃCZONE SUKCESEM!")
    print("=" * 60)
    
    # Uruchom demonstracje
    print("\\n" + "=" * 60)
    print("DEMONSTRACJE UŻYCIA")
    print("=" * 60)
    run_all_demos()
    
    print("\\n" + "=" * 60)
    print("PROGRAM ZAKOŃCZONY")
    print("=" * 60)


if __name__ == "__main__":
    main()