# iterator.py
from abc import ABC, abstractmethod
from typing import Any, List, Optional
import itertools


# Интерфейс итератора
class Iterator(ABC):
    @abstractmethod
    def has_next(self) -> bool:
        pass
    
    @abstractmethod
    def next(self) -> Any:
        pass
    
    @abstractmethod
    def reset(self) -> None:
        pass


# Конкретные итераторы
class ListIterator(Iterator):
    def __init__(self, items: List[Any]):
        self._items = items
        self._index = 0
    
    def has_next(self) -> bool:
        return self._index < len(self._items)
    
    def next(self) -> Any:
        if self.has_next():
            item = self._items[self._index]
            self._index += 1
            return item
        raise StopIteration("Достигнут конец коллекции")
    
    def reset(self) -> None:
        self._index = 0
    
    def current_position(self) -> int:
        return self._index


class RangeIterator(Iterator):
    def __init__(self, start: int, end: int, step: int = 1):
        self._start = start
        self._end = end
        self._step = step
        self._current = start
    
    def has_next(self) -> bool:
        if self._step > 0:
            return self._current < self._end
        else:
            return self._current > self._end
    
    def next(self) -> int:
        if self.has_next():
            value = self._current
            self._current += self._step
            return value
        raise StopIteration("Достигнут конец диапазона")
    
    def reset(self) -> None:
        self._current = self._start


class FilterIterator(Iterator):
    def __init__(self, items: List[Any], condition_func):
        self._items = items
        self._condition = condition_func
        self._index = 0
        self._find_next_valid()
    
    def _find_next_valid(self) -> None:
        """Находим следующий элемент, удовлетворяющий условию"""
        while self._index < len(self._items):
            if self._condition(self._items[self._index]):
                break
            self._index += 1
    
    def has_next(self) -> bool:
        return self._index < len(self._items)
    
    def next(self) -> Any:
        if self.has_next():
            item = self._items[self._index]
            self._index += 1
            self._find_next_valid()
            return item
        raise StopIteration("Достигнут конец коллекции")
    
    def reset(self) -> None:
        self._index = 0
        self._find_next_valid()


# Коллекция с поддержкой итератора
class Collection:
    def __init__(self, items: List[Any]):
        self._items = items
    
    def create_iterator(self) -> Iterator:
        return ListIterator(self._items)
    
    def create_filter_iterator(self, condition_func) -> Iterator:
        return FilterIterator(self._items, condition_func)
    
    def __iter__(self):
        """Поддержка Python-итератора"""
        return iter(self._items)
    
    def get_items(self) -> List[Any]:
        return self._items.copy()


# Пример использования
def demo_iterator():
    print("\n" + "=" * 60)
    print("PATTERN: ITERATOR (Итератор)")
    print("=" * 60)
    
    # Пример 1: Итерация по списку
    print("\n1. Итерация по списку:")
    items = ['Apple', 'Banana', 'Cherry', 'Date', 'Elderberry']
    collection = Collection(items)
    
    print("Использование кастомного итератора:")
    iterator = collection.create_iterator()
    while iterator.has_next():
        print(f"  - {iterator.next()}")
    
    # Пример 2: Итератор с фильтром
    print("\n2. Итератор с фильтром (только фрукты с 'a'):")
    def contains_a(item):
        return 'a' in item.lower()
    
    filter_iterator = collection.create_filter_iterator(contains_a)
    while filter_iterator.has_next():
        print(f"  - {filter_iterator.next()}")
    
    # Пример 3: Range итератор
    print("\n3. Range итератор:")
    range_iter = RangeIterator(1, 10, 2)
    while range_iter.has_next():
        print(f"  - {range_iter.next()}", end=" ")
    print()
    
    # Пример 4: Использование в цикле for (Python стиль)
    print("\n4. Использование в цикле for (Python итератор):")
    for item in collection:
        print(f"  - {item}")
    
    # Пример 5: Продвинутый итератор
    print("\n5. Продвинутый пример - итерация по вложенным структурам:")
    nested_data = [
        [1, 2, 3],
        ['a', 'b', 'c'],
        [True, False, True]
    ]
    
    class FlattenIterator(Iterator):
        def __init__(self, nested_list):
            self._flat_list = list(itertools.chain(*nested_list))
            self._iterator = ListIterator(self._flat_list)
        
        def has_next(self):
            return self._iterator.has_next()
        
        def next(self):
            return self._iterator.next()
        
        def reset(self):
            self._iterator.reset()
    
    flatten_iter = FlattenIterator(nested_data)
    print("Сплющенный список:", end=" ")
    while flatten_iter.has_next():
        print(flatten_iter.next(), end=" ")
    print()
