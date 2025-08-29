
from classes.storage import Storage


class Store(Storage):
    def __init__(self, items, capacity=100):
        super().__init__(items, capacity)

    def add(self, title, quantity):
        'увеличивает запас items'
        if quantity > self._capacity:
            return ValueError('Склад заполнен')
        else:
            if title in self.get_items():
                self._items[title] += quantity
            else:
                self._items[title] = quantity
            self._capacity -= quantity
            return print(f'На склад отгружен {title}, {quantity} шт.')

    def remove(self, title, quantity):
        "уменьшает запас items"
        if self.get_items().get(title) is not None:
            if quantity > self.get_items().get(title):
                print(f'На складе недостаточно {title}, в наличии {self._items[title]}шт.')
                return False
            else:
                self._items[title] -= quantity
                self._capacity += quantity
                return print(f'Со склада отгружен {title}, {quantity} шт.')
        else:
            print(f'товар не найден на складе')
            return False

    def get_free_space(self, title):
        return self._capacity

    def get_items(self):
        'возвращает сожержание склада в словаре'
        return self._items

    def get_unique_items_count(self, title):
        'возвращает количество уникальных товаров'
        return len(self.get_items().keys())

    def get_list_items(self):
        print(f'На складе хранится:')
        for t, q in self.get_items().items():
            if q != 0:
                print(f'{t} - {q} шт')
        return ''

