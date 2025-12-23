# strategy.py
from abc import ABC, abstractmethod
from typing import List
import time


# Strategy Interface
class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, data: List[int]) -> List[int]:
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        pass


# Concrete Strategies
class BubbleSortStrategy(SortingStrategy):
    def sort(self, data: List[int]) -> List[int]:
        """Реализация сортировки пузырьком"""
        arr = data.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    def get_name(self) -> str:
        return "Bubble Sort"


class QuickSortStrategy(SortingStrategy):
    def _quick_sort(self, arr: List[int]) -> List[int]:
        """Вспомогательный метод для быстрой сортировки"""
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return self._quick_sort(left) + middle + self._quick_sort(right)
    
    def sort(self, data: List[int]) -> List[int]:
        """Реализация быстрой сортировки"""
        return self._quick_sort(data.copy())
    
    def get_name(self) -> str:
        return "Quick Sort"


class InsertionSortStrategy(SortingStrategy):
    def sort(self, data: List[int]) -> List[int]:
        """Реализация сортировки вставками"""
        arr = data.copy()
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and key < arr[j]:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr
    
    def get_name(self) -> str:
        return "Insertion Sort"


# Context
class Sorter:
    def __init__(self, strategy: SortingStrategy = None):
        self._strategy = strategy
    
    def set_strategy(self, strategy: SortingStrategy) -> None:
        """Установка стратегии сортировки"""
        self._strategy = strategy
    
    def sort_data(self, data: List[int]) -> List[int]:
        """Сортировка данных с использованием текущей стратегии"""
        if not self._strategy:
            raise ValueError("Стратегия не установлена")
        
        print(f"Используется стратегия: {self._strategy.get_name()}")
        start_time = time.time()
        result = self._strategy.sort(data)
        end_time = time.time()
        
        print(f"Время выполнения: {end_time - start_time:.6f} секунд")
        return result
    
    def sort_with_stats(self, data: List[int]) -> dict:
        """Сортировка с возвратом статистики"""
        if not self._strategy:
            raise ValueError("Стратегия не установлена")
        
        start_time = time.time()
        result = self._strategy.sort(data)
        end_time = time.time()
        
        return {
            'strategy': self._strategy.get_name(),
            'result': result,
            'time': end_time - start_time,
            'original_length': len(data)
        }


# Пример использования
def demo_strategy():
    print("=" * 60)
    print("PATTERN: STRATEGY (Стратегия)")
    print("=" * 60)
    
    # Тестовые данные
    test_data = [64, 34, 25, 12, 22, 11, 90, 5, 77, 33]
    print(f"Исходные данные: {test_data}")
    
    # Создаем контекст
    sorter = Sorter()
    
    # Используем разные стратегии
    strategies = [
        BubbleSortStrategy(),
        QuickSortStrategy(),
        InsertionSortStrategy()
    ]
    
    for strategy in strategies:
        sorter.set_strategy(strategy)
        sorted_data = sorter.sort_data(test_data)
        print(f"Результат: {sorted_data[:10]}...")  # Показываем первые 10 элементов
        print("-" * 40)
    
    # Сравнение производительности
    print("\nСравнение производительности стратегий:")
    comparison = []
    for strategy in strategies:
        sorter.set_strategy(strategy)
        stats = sorter.sort_with_stats(test_data * 100)  # Увеличиваем данные для теста
        comparison.append(stats)
    
    for stats in comparison:
        print(f"{stats['strategy']}: {stats['time']:.6f} сек")