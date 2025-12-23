# proxy.py
from abc import ABC, abstractmethod
import time
from typing import Optional


# Subject Interface
class Database(ABC):
    @abstractmethod
    def execute_query(self, query: str) -> str:
        pass
    
    @abstractmethod
    def connect(self) -> bool:
        pass


# Real Subject
class RealDatabase(Database):
    def __init__(self, database_name: str):
        self._database_name = database_name
        self._connected = False
    
    def connect(self) -> bool:
        """Имитация подключения к базе данных"""
        print(f"Подключение к базе данных '{self._database_name}'...")
        time.sleep(1)  # Имитация задержки подключения
        self._connected = True
        print("Подключение установлено!")
        return True
    
    def execute_query(self, query: str) -> str:
        """Имитация выполнения SQL-запроса"""
        if not self._connected:
            raise ConnectionError("Нет подключения к базе данных")
        
        print(f"Выполнение запроса: {query}")
        time.sleep(0.5)  # Имитация времени выполнения
        
        # Имитация результата запроса
        if "SELECT" in query.upper():
            return "Результаты SELECT запроса: [данные...]"
        elif "INSERT" in query.upper():
            return "Запись успешно добавлена"
        elif "UPDATE" in query.upper():
            return "Данные успешно обновлены"
        elif "DELETE" in query.upper():
            return "Данные успешно удалены"
        else:
            return "Запрос выполнен"


# Proxy
class DatabaseProxy(Database):
    def __init__(self, database_name: str, user_role: str = "user"):
        self._database_name = database_name
        self._user_role = user_role
        self._real_database: Optional[RealDatabase] = None
        self._query_cache = {}
    
    def _get_real_database(self) -> RealDatabase:
        """Ленивая инициализация реальной базы данных"""
        if self._real_database is None:
            self._real_database = RealDatabase(self._database_name)
        return self._real_database
    
    def connect(self) -> bool:
        """Проверка прав доступа перед подключением"""
        if self._user_role not in ["admin", "user", "guest"]:
            print(f"Ошибка: Роль '{self._user_role}' не поддерживается")
            return False
        
        if self._user_role == "guest":
            print("Гостевой доступ: только чтение")
        
        return self._get_real_database().connect()
    
    def execute_query(self, query: str) -> str:
        """Прокси с проверкой прав доступа и кэшированием"""
        # Проверка прав доступа
        if self._user_role == "guest" and any(cmd in query.upper() for cmd in ["INSERT", "UPDATE", "DELETE"]):
            return "Ошибка: Гостевой доступ разрешает только SELECT запросы"
        
        if self._user_role == "user" and "DROP" in query.upper():
            return "Ошибка: У пользователя нет прав на DROP операции"
        
        # Кэширование результатов SELECT запросов
        if "SELECT" in query.upper():
            if query in self._query_cache:
                print(f"Возвращаем кэшированный результат для: {query}")
                return f"[КЭШ] {self._query_cache[query]}"
        
        # Логирование
        print(f"[ПРОКСИ] Пользователь '{self._user_role}' выполняет: {query}")
        
        # Выполнение запроса
        result = self._get_real_database().execute_query(query)
        
        # Кэширование
        if "SELECT" in query.upper():
            self._query_cache[query] = result
        
        return result
    
    def clear_cache(self) -> None:
        """Очистка кэша"""
        self._query_cache.clear()
        print("Кэш очищен")


# Пример использования
def demo_proxy():
    print("\n" + "=" * 60)
    print("PATTERN: PROXY (Прокси)")
    print("=" * 60)
    
    # Тестируем разные роли пользователей
    roles = ["admin", "user", "guest"]
    queries = [
        "SELECT * FROM users",
        "INSERT INTO users (name, email) VALUES ('John', 'john@example.com')",
        "UPDATE users SET email = 'new@example.com' WHERE id = 1",
        "DELETE FROM users WHERE id = 1",
        "DROP TABLE users",
        "SELECT * FROM products"
    ]
    
    for role in roles:
        print(f"\n{'='*40}")
        print(f"Тестирование роли: {role.upper()}")
        print(f"{'='*40}")
        
        proxy = DatabaseProxy("company_db", role)
        
        # Подключение
        if not proxy.connect():
            continue
        
        # Выполнение запросов
        for i, query in enumerate(queries, 1):
            print(f"\nЗапрос {i}: {query}")
            try:
                result = proxy.execute_query(query)
                print(f"Результат: {result}")
            except Exception as e:
                print(f"Ошибка: {e}")
        
        # Повторный SELECT для демонстрации кэширования
        if role == "admin":
            print("\n" + "-"*40)
            print("Демонстрация кэширования:")
            print("Повторный SELECT запрос (должен вернуться из кэша):")
            result = proxy.execute_query("SELECT * FROM users")
            print(f"Результат: {result}")
            
            # Очистка кэша
            proxy.clear_cache()
