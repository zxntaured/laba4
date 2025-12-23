# chain_of_responsibility.py
from abc import ABC, abstractmethod
from enum import Enum
from typing import Optional


# Типы запросов
class RequestType(Enum):
    LOGIN = "login"
    PAYMENT = "payment"
    ADMIN = "admin"
    UNKNOWN = "unknown"


# Класс запроса
class Request:
    def __init__(self, request_type: RequestType, data: dict):
        self.type = request_type
        self.data = data
        self.processed_by = []
    
    def __str__(self):
        return f"Request(type={self.type.value}, data={self.data})"


# Интерфейс обработчика
class Handler(ABC):
    def __init__(self):
        self._next_handler: Optional['Handler'] = None
    
    def set_next(self, handler: 'Handler') -> 'Handler':
        """Установка следующего обработчика в цепочке"""
        self._next_handler = handler
        return handler
    
    @abstractmethod
    def handle(self, request: Request) -> Optional[str]:
        """Обработка запроса"""
        pass
    
    def _handle_next(self, request: Request) -> Optional[str]:
        """Передача запроса следующему обработчику"""
        if self._next_handler:
            return self._next_handler.handle(request)
        return None


# Конкретные обработчики
class AuthenticationHandler(Handler):
    def handle(self, request: Request) -> Optional[str]:
        if request.type == RequestType.LOGIN:
            username = request.data.get('username')
            password = request.data.get('password')
            
            # Простая проверка аутентификации
            if username == "admin" and password == "admin123":
                request.processed_by.append(self.__class__.__name__)
                return f"Аутентификация успешна для пользователя: {username}"
            else:
                return "Ошибка аутентификации: неверные учетные данные"
        
        # Передаем следующему обработчику
        return self._handle_next(request)


class PaymentHandler(Handler):
    def handle(self, request: Request) -> Optional[str]:
        if request.type == RequestType.PAYMENT:
            amount = request.data.get('amount', 0)
            card_number = request.data.get('card_number', '')
            
            # Простая проверка платежа
            if amount > 0 and len(card_number) == 16:
                request.processed_by.append(self.__class__.__name__)
                return f"Платеж на сумму {amount} обработан успешно"
            else:
                return "Ошибка платежа: неверные данные"
        
        # Передаем следующему обработчику
        return self._handle_next(request)


class AdminHandler(Handler):
    def handle(self, request: Request) -> Optional[str]:
        if request.type == RequestType.ADMIN:
            action = request.data.get('action', '')
            
            # Проверка прав администратора
            if action in ['backup', 'restart', 'update']:
                request.processed_by.append(self.__class__.__name__)
                return f"Административное действие '{action}' выполнено"
            else:
                return f"Неизвестное административное действие: {action}"
        
        # Передаем следующему обработчику
        return self._handle_next(request)


class DefaultHandler(Handler):
    """Обработчик по умолчанию для необработанных запросов"""
    def handle(self, request: Request) -> Optional[str]:
        request.processed_by.append(self.__class__.__name__)
        return f"Запрос типа '{request.type.value}' не может быть обработан"


# Фасад для создания цепочки
class RequestProcessor:
    def __init__(self):
        # Создаем цепочку обработчиков
        self.authentication = AuthenticationHandler()
        self.payment = PaymentHandler()
        self.admin = AdminHandler()
        self.default = DefaultHandler()
        
        # Настраиваем цепочку
        self.authentication.set_next(self.payment).set_next(self.admin).set_next(self.default)
    
    def process_request(self, request_type: RequestType, data: dict) -> str:
        """Обработка запроса через цепочку"""
        request = Request(request_type, data)
        result = self.authentication.handle(request)
        
        return {
            'result': result,
            'request': str(request),
            'processed_by': request.processed_by
        }


# Пример использования
def demo_chain_of_responsibility():
    print("\n" + "=" * 60)
    print("PATTERN: CHAIN OF RESPONSIBILITY (Цепочка обязанностей)")
    print("=" * 60)
    
    # Создаем процессор запросов
    processor = RequestProcessor()
    
    # Тестовые запросы
    test_requests = [
        (RequestType.LOGIN, {'username': 'admin', 'password': 'admin123'}),
        (RequestType.LOGIN, {'username': 'user', 'password': 'wrong'}),
        (RequestType.PAYMENT, {'amount': 1000, 'card_number': '1234567812345678'}),
        (RequestType.PAYMENT, {'amount': -100, 'card_number': '123'}),
        (RequestType.ADMIN, {'action': 'backup'}),
        (RequestType.ADMIN, {'action': 'unknown_action'}),
        (RequestType.UNKNOWN, {'data': 'test'}),
    ]
    
    # Обрабатываем каждый запрос
    for request_type, data in test_requests:
        print(f"\nОбработка запроса: type={request_type.value}, data={data}")
        result = processor.process_request(request_type, data)
        
        print(f"  Результат: {result['result']}")
        print(f"  Обработан: {result['processed_by']}")
