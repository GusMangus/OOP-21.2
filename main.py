from classes.request import Request
from classes.shop import Shop
from classes.store import Store


def main():
    shop = Shop(items={
        "собачки": 2,
        "печеньки": 3
    })

    store = Store(items={
        "собачки": 4,
        "печеньки": 3,
        "коробки": 5
    })
    print('Добрый день! \n Для корректной работы запрос должен быть составлен по примеру: \n'
          'Доставить (кол-во) (товар) из склад в магазин \n'
          'Чтобы завершить сессию, введите "стоп"')

    while True:

        data = input('Введите запрос: ').lower()
        if data == 'стоп':
            break

        def its_ok():
            if len(data.split()) == 7:
                return True
            else:
                return ValueError, print("Проверьте запрос")

        if its_ok() is True:
            request = Request(data)

            if request.to_ == 'магазин':
                if store.remove(request.product_, request.amount_) is not False:
                    shop.add(request.product_, request.amount_)
                    store.get_list_items()
                    shop.get_list_items()
            else:
                if shop.remove(request.product_, request.amount_) is not False:
                    store.add(request.product_, request.amount_)
                    store.get_list_items()
                    shop.get_list_items()



if __name__ == "__main__":
    main()

# def check_qnt():
#     if request.from_ == 'магазин':
#         return request.product_ in shop.get_items()
#     if request.from_ == 'склад':
#         return request.product_ in store.get_items()
#
#
# if check_qnt():
#         else:
#             return ValueError, print("Нет на складе")