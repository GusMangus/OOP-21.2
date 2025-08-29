from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def __init__(self, items, capacity):
        self._items = items
        self._capacity = capacity

    @abstractmethod
    def add(self, title, quantity):
        'увеличивает запас items'
        pass

    @abstractmethod
    def remove(self, title, quantity):
        "уменьшает запас items"
        pass

    @abstractmethod
    def get_free_space(self, title):
        ' вернуть количество свободных мест'
        pass

    @abstractmethod
    def get_items(self):
        'возвращает сожержание склада в словаре'
        pass

    @abstractmethod
    def get_unique_items_count(self):
        'возвращает количество уникальных товаров'
        pass