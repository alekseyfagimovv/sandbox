# # Фильтрация по статусу "confirmed" и значению "price" int
# raw_bookings = [
#     {"booking_id": 1, "room": "Standard", "price": 100, "status": "confirmed"},
#     {"booking_id": 2, "room": "Suite", "price": 250, "status": "pending"},
#     {"booking_id": 3, "room": "Standard", "price": "100", "status": "confirmed"},  # Ошибка: price — строка!
#     {"booking_id": 4, "room": "Deluxe"},  # Ошибка: нет ключа price и status!
#     {"booking_id": 5, "room": "Suite", "price": 300, "status": "confirmed"},
# ]

# def process_bookings(bookings) -> list:
#     new_bookings = []
#     for i in bookings:
#         if i.get("status") == "confirmed" and isinstance(i.get("price"), int):
#             new_bookings.append(i["room"])
#     return new_bookings
# query = process_bookings(raw_bookings)
# print(query)



# # Фильтрация по "user_id" int и "user_id" > 0, далее по возрастанию если кратное число
# raw_logs= [{"user_id": 10, "event": "click"}, 
#             {"user_id": "5", "event": "login"}, 
#             {"user_id": 10, "event": "view"}, 
#             {"user_id": None, "event": "click"}, 
#             {"user_id": -2, "event": "logout"}, 
#             {"user_id": 4, "event": "click"}]

# def filt_logs(raw_logs: list[dict]) -> list[int]:
#     unique_id = {item.get("user_id") for item in raw_logs if isinstance(item.get("user_id"), int) and item.get("user_id") > 0}   
#     return sorted(item for item in unique_id if item % 2 == 0)  
# result = filt_logs(raw_logs)
# print(result)



# # Выделение определенного объема символов через генератор 
# import typing


# def chunk_pipeline(items: list[int], chunk_size: int) -> typing.Iterator[list[int]]:
#     for i in range(0, len(items), chunk_size):
#         step = i + chunk_size
#         yield items[i:step]

#     # Или yield items[i : i + chunk_size]

# ids = [1, 2, 3, 4, 5]
# chunk_size = 2

# for chunk in chunk_pipeline(ids, chunk_size): print(chunk)


# # Геттер Сеттер Фильтрация входного значения через ООП 
# class Wallet:
#     def __init__(self, initial_balance: float):
#         self.balance = initial_balance

#     @property
#     def balance(self) -> float: 
#         return self._balance
    
#     @balance.setter 
#     def balance(self, new_balance: float):
#         if new_balance < 0:
#             raise ValueError("Коммерческий текст ошибки!")
#         self._balance = new_balance

# wallet = Wallet(100)
# print(wallet.balance)
# wallet.balance = 250
# print(wallet.balance)
# wallet.balance = -50



# # Безопасное клонирование структуры корзины покупок пользователя 
# # перед применением скидочного промокода, 
# # чтобы не повредить исходные данные в сессии кэша, copy deepcopy но без них
# from typing import Any


# def apply_discount(cart: dict[str, Any], discount: float) -> dict[str, Any]:
#     new_items = [
#         {**item, "price": item.get('price') * (1 - discount)} for item in cart.get("items", [])
#     ]
#     return {"promo_applied": True,
#           "items": new_items
# }

# source_cart = {"promo_applied": False, "items": [{"name": "Python Book", "price": 100}]}
# new_cart = apply_discount(source_cart, 0.1)
# print(new_cart)
# print(source_cart)



# # Оптимизация валидатора статусов заказов для предотвращения 
# # багов при сравнении динамических данных в памяти.
# def validate_status(status_id: int | str, expected_id: int | str) -> bool:
#     first = status_id == expected_id
#     second = status_id is expected_id
#     return first and second

# value = 999
# second = int('999')
# print(validate_status(200, 200))
# print(validate_status(second, value))

# def verify_token(incoming_token: str, master_token: str) -> bool:
#     first = incoming_token == master_token
#     second = incoming_token is master_token
#     return first and second

# print(verify_token('admin', 'admin'))
# print(verify_token('1', str(1)))


# # Безопасный парсинг JSON-ответа от внешнего микросервиса бронирования, 
# # где могут прийти битые или неверные данные.
# import json


# def parse_api_response(raw_data: str) -> dict | None:
#     try:
#         result = json.loads(raw_data)
#         if isinstance(result, dict):
#             return result
#         else:
#             raise TypeError("Response is not a dictionary")
#     except (TypeError, json.JSONDecodeError):
#         return None
    
# print(parse_api_response('{"status": "ok"}'))
# print(parse_api_response('{"status": "ok"'))
# print(parse_api_response(''))



# #Функция обёртка с любым количеством аргументов и вызовом имени функции 
# from functools import wraps


# def track_api_call(func):
#     @wraps(func) 
#     def wrapper(*args, **kwargs): 
#         print("[LOG]: Старт")
#         result = func(*args, **kwargs) 
#         print(f"[API LOG] Вызвана функция: {func.__name__} | Передано позиционных аргументов: {len(args)}")
#         print("[LOG]: Финиш")
#         return result 
#     return wrapper

# @track_api_call
# def create_booking(user_id: int, room_type: str):
#     return f"Booking {room_type} for {user_id} created"

# print(create_booking(2, "тип комнаты"))



# # Реализуйте функцию-генератор, которая принимает на вход список словарей (сырые логи) 
# # и лениво фильтрует только успешные транзакции (статус "success") НЕДОДЕЛАЛ
# import sys
# from typing import Any, Iterator

# raw_logs = [{"id": 1, "status": "success", "card_pan": "4444...1111", "amount": 100}, 
#             {"id": 2, "status": "failed", "card_pan": "5555...2222", "amount": 200}, 
#             {"id": 3, "status": "success", "amount": 300}]

# def filter_success(raw_data: list[dict]) -> Any:
#     for item in raw_data:
#         if item.get('status') == 'success':
#             yield {k: v for k, v in item.items() if k != 'card_pan'}

# def batch_to_send(success_data: Iterator) -> Any:
#     try:
#         return {item.get('id'): item for item in success_data}
#     except KeyError:
#         return {item.get('id'): item for item in success_data}

# result = batch_to_send(filter_success(raw_logs))
# print(result)

# print(sys.getsizeof(list))
# print(sys.getsizeof(dict))



# # Реализуйте функцию-генератор, которая принимает на вход список словарей (сырые логи) 
# # и лениво фильтрует только успешные транзакции (статус "success") и избавляется от 
# # чувствительных данных (данных карты клиента)
# import sys
# from typing import Any, Iterator

# raw_logs = [{"id": 1, "status": "success", "card_pan": "4444...1111", "amount": 100}, 
#             {"id": 2, "status": "failed", "card_pan": "5555...2222", "amount": 200}, 
#             {"id": 3, "status": "success", "amount": 300}]

# def filter_success(raw_data: list[dict]) -> Any:
#     for item in raw_data:
#         if item.get('status') == 'success':
#             yield {k: v for k, v in item.items() if k != 'card_pan'}

# def batch_to_send(success_data: Iterator) -> Any:
#     result = {}
#     for item in success_data:
#         try:
#             transaction_id = item['id']
#             result[transaction_id] = item
#         except KeyError:
#             continue
#     return result            

# result = batch_to_send(filter_success(raw_logs))
# for chunk in filter_success(raw_logs): print(chunk)
# print(result)


# print(sys.getsizeof([]))
# print(sys.getsizeof({}))


# # Декоратор для функции обработки платежа который показывает какая ошибка в функции появилась
# from functools import wraps
 

# def log_action(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         try:
#             result = func(*args, **kwargs)
#             return result
#         except Exception:
#             print(f'[ERROR] {func.__name__} failed')
#             raise
#     return wrapper

# @log_action
# def process_payment(amount: int):
#     """Обработка платежа."""
#     if amount < 0:
#         raise ValueError("Сумма не может быть отрицательной")
#     return True

# print(process_payment.__name__)
# print(process_payment.__doc__)
# process_payment(-50)




# def generate_boundary_tests(min_val: int, max_val: int) -> list[int]:
#     if min_val > max_val:
#         raise ValueError("Макс. число не может быть меньше мин. ")
#     return sorted({
#         min_val - 1, min_val, min_val + 1,
#         max_val - 1, max_val, max_val + 1
#     })
 
# res = generate_boundary_tests(5, 6)
# print(res)


# from functools import wraps
# import httpx
   
# def retry(times=3):
#     def decorator(func):
#         @wraps(func)
#         def wrapper(*args, **kwargs):
#             attempts = times
#             while attempts > 0:
#                 try:
#                     return func(*args, **kwargs)
#                 except Exception as e:
#                     attempts -= 1
#                     print(f"Ошибка {e}! Осталось попыток: {attempts}")
#                     if attempts == 0:
#                         raise
#         return wrapper
#     return decorator

# @retry(times=3)
# def request():
#     r = httpx.get("https://wikimapia.org/")
#     print(r.status_code)

# request()



# from functools import wraps
# import time

# def timer():
#     def decorator(func):
#         @wraps(func)
#         def wrapper(*args, **kwargs):
#                 start = time.perf_counter()
#                 result = func(*args, **kwargs)
#                 elapsed = time.perf_counter() - start
#                 print(f"Функция {func.__name__} выполнилась за {elapsed} сек")
#                 return result
#         return wrapper
#     return decorator


# @timer()
# def request():
#     r = httpx.get("https://wikimapia.org/")
#     print(r.status_code)

# request()

# count = 0
# def count_calls(reset=False):
#     def decorator(func):
#         @wraps(func)
#         def wrapper(*args, **kwargs):
#             global count
#             if reset:
#                 count = 0
#             count += 1
#             print(f"Функция {func.__name__} вызвана {count} раз")
#             return func(*args, **kwargs)
#         return wrapper
#     return decorator


# @count_calls(reset=True)
# def any():
#     print("done!")

# any()
 

# import time

# class TimerContext:
#     def __enter__(self):
#         self.start = time.perf_counter()
#         return self  # Можно вернуть self, чтобы использовать внутри with
    
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         elapsed = time.perf_counter() - self.start
#         print(f"Блок выполнился за {elapsed} сек")
#         return False  # Не проглатываем исключения

# # Использование:
# with TimerContext():
#     time.sleep(0.5)  # Какой-то код
# # Вывод: Блок выполнился за 0.500... сек

# def check_status(code):
#     if code == 200:
#         return "OK"
#     elif code == 404:  
#         return "Not Found"
#     else:
#         return "Error"

# user = {"id": 101, "name": "Alex", "role": "admin"}

# def is_admin(user_data):
#     return user_data.get("role") == "admin"

# class ApiClient:
#     def __init__(self, base_url):
#         self.base_url = base_url 

#     def get_full_url(self, endpoint):
#         return self.base_url + endpoint
    
# def safe_divide(a, b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         return "На ноль делить нельзя"

# codes = [200, 404, 200, 500, 201, 400]
# errors = [i for i in codes if i >= 400]


# auth_header = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"

# def extract_token(header):
#     if  " " not in header:
#         return None
#     value = header.split(" ")
#     return value[1]

# elements = [1, 2, 2, 3, 1, 4]

# def get_unique_items(items):
#     result = []
#     for i in items:
#         if i not in result:
#             result.append(i)
#     return result 

# print(get_unique_items(elements))

# api_response = {
#     "orders": [
#         {"id": 101, "status": "paid", "amount": 1500, "is_test": False},
#         {"id": 102, "status": "pending", "amount": 2000, "is_test": False},
#         {"id": 103, "status": "paid", "amount": 500},
#         {"id": 104, "status": "paid", "amount": 3000, "is_test": True},
#         {"id": 105, "status": "paid", "amount": 1200},
#     ]
# }

# def get_valid_order_ids(response: dict) -> list:
#     valid_ids = []
#     for order in response.get("orders", []):
#         is_paid = order.get("status") == "paid"
#         is_big_amount = order.get("amount", 0) > 1000
#         is_not_test = not order.get("is_test", False)

#         if is_paid and is_big_amount and is_not_test:
#             valid_ids.append(order["id"])

#     return valid_ids

# print(get_valid_order_ids(api_response))


# expected_tags = ["smoke", "auth", "api", "regression"]
# actual_tags = ["api", "smoke", "ui", "critical"]

# def compare_tags(expected: list, actual: list) -> dict:
#     exp_set = set(expected)
#     act_set = set(actual)
#     missing = sorted(exp_set - act_set)
#     unexpected = sorted(act_set - exp_set)
#     return {"missing": missing, "unexpected": unexpected}

# print(compare_tags(expected_tags, actual_tags))

# class ApiClient:
#     def __init__(self, base_url: str):
#         self.base_url = base_url
#         self._token = None

#     def set_token(self, token: str):
#         self._token = token

#     def get_auth_headers(self) -> dict:
#         if self._token is None: 
#             raise ValueError("Токен не задан")
#         return {"Authorization": f"Bearer {self._token}"}
    
# class BasePage:
#     def __init__(self, url: str):
#         self.url = url

#     def open(self):
#         print(f"Открываю страницу: {self.url}")

#     def get_title(self): 
#         return "Базовая страница"
    
# class LoginPage(BasePage):
#     def __init__(self):
#         super().__init__("https://site.ru")

#     def get_title(self):
#         return "Страница входа"
    
#     def login(self, user: str):
#         print(f"Вхожу под пользователем {user} на {self.url}")

        
# class Product:
#     def __init__(self, name: str, price: int):
#         self.name = name
#         self.price = price

#     @staticmethod
#     def is_valid_price(price: int) -> bool:
#         return price > 0
        
#     @classmethod
#     def create_free_sample(cls, name: str):
#         return cls(name, 0)
    


# class User:
#     def __init__(self, login, role):
#         self.login = login
#         self.role = role
    
#     def get_info(self):
#         return f"Пользователь: {self.login}, роль: {self.role}"
    
# user =  User("admin", "manager")

# print(user.get_info())


results = [
    "test_login passed",
    "test_logout passed",
    "test_cart failed",
    "test_checkout skipped",
    "test_profile failed",
]

# Посчитать количество тестов в каждом статусе.
# Собрать список имён упавших тестов (в том же порядке, что и на входе).
# Вернуть словарь:
# {
#     "passed": int,
#     "failed": int,
#     "skipped": int,
#     "failed_tests": list[str],
# }

# {
#     "passed": 2,
#     "failed": 2,
#     "skipped": 1,
#     "failed_tests": ["test_cart", "test_profile"],
# }


def summarize(results: list[str]) -> dict:
    summary = {"passed": 0, "failed": 0, "skipped": 0, "failed_tests": []}

    for line in results:
        name, status = line.split()
        if status in summary:            # passed / failed / skipped
            summary[status] += 1
        if status == "failed":
            summary["failed_tests"].append(name)
    return summary

print(summarize(results))