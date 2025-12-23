# adapter.py
from abc import ABC, abstractmethod


# Несовместимый интерфейс (сторонняя библиотека)
class ExternalWeatherService:
    """Сторонний сервис погоды с несовместимым интерфейсом"""
    
    def get_weather_by_city_code(self, city_code: int) -> dict:
        """Получение погоды по коду города"""
        # Имитация работы с внешним API
        weather_data = {
            1: {"city": "Moscow", "temp_c": 20, "condition": "Sunny"},
            2: {"city": "London", "temp_c": 15, "condition": "Cloudy"},
            3: {"city": "New York", "temp_c": 25, "condition": "Clear"}
        }
        return weather_data.get(city_code, {"city": "Unknown", "temp_c": 0, "condition": "Unknown"})
    
    def get_forecast_by_coordinates(self, lat: float, lon: float) -> list:
        """Получение прогноза по координатам"""
        # Имитация работы с внешним API
        return [
            {"day": "Today", "temp": 20, "condition": "Sunny"},
            {"day": "Tomorrow", "temp": 18, "condition": "Cloudy"},
            {"day": "Day after", "temp": 22, "condition": "Rainy"}
        ]
    
    def get_weather_in_fahrenheit(self, city: str) -> float:
        """Получение температуры в Фаренгейтах"""
        # Имитация работы с внешним API
        temps = {"Moscow": 68.0, "London": 59.0, "New York": 77.0}
        return temps.get(city, 32.0)


# Целевой интерфейс (наш интерфейс)
class WeatherService(ABC):
    """Наш целевой интерфейс для работы с погодой"""
    
    @abstractmethod
    def get_temperature(self, city_name: str, unit: str = "celsius") -> float:
        pass
    
    @abstractmethod
    def get_condition(self, city_name: str) -> str:
        pass
    
    @abstractmethod
    def get_forecast(self, city_name: str, days: int = 3) -> list:
        pass


# Адаптер
class WeatherServiceAdapter(WeatherService):
    """Адаптер для стороннего сервиса погоды"""
    
    def __init__(self):
        self._external_service = ExternalWeatherService()
        self._city_codes = {"Moscow": 1, "London": 2, "New York": 3}
    
    def _get_city_code(self, city_name: str) -> int:
        """Конвертация имени города в код"""
        return self._city_codes.get(city_name, 0)
    
    def get_temperature(self, city_name: str, unit: str = "celsius") -> float:
        """Получение температуры в указанных единицах"""
        city_code = self._get_city_code(city_name)
        
        if unit.lower() == "celsius":
            # Используем сторонний сервис
            weather_data = self._external_service.get_weather_by_city_code(city_code)
            return weather_data.get("temp_c", 0.0)
        elif unit.lower() == "fahrenheit":
            # Используем другой метод стороннего сервиса
            return self._external_service.get_weather_in_fahrenheit(city_name)
        else:
            raise ValueError(f"Неизвестная единица измерения: {unit}")
    
    def get_condition(self, city_name: str) -> str:
        """Получение погодных условий"""
        city_code = self._get_city_code(city_name)
        weather_data = self._external_service.get_weather_by_city_code(city_code)
        return weather_data.get("condition", "Unknown")
    
    def get_forecast(self, city_name: str, days: int = 3) -> list:
        """Получение прогноза погоды"""
        # Для простоты используем фиктивные координаты
        lat, lon = 55.7558, 37.6173  # Координаты Москвы
        
        forecast_data = self._external_service.get_forecast_by_coordinates(lat, lon)
        
        # Адаптируем данные под наш формат
        adapted_forecast = []
        for i, day_data in enumerate(forecast_data[:days]):
            adapted_forecast.append({
                "city": city_name,
                "day": day_data["day"],
                "temperature": day_data["temp"],
                "condition": day_data["condition"],
                "day_number": i + 1
            })
        
        return adapted_forecast


# Дополнительный адаптер для другого сервиса
class SimpleWeatherService:
    """Еще один сервис с другим интерфейсом"""
    
    def fetch_weather(self, location: str) -> dict:
        return {
            "location": location,
            "temperature": 22.5,
            "humidity": 65,
            "wind_speed": 5.2
        }


class SimpleWeatherAdapter(WeatherService):
    """Адаптер для SimpleWeatherService"""
    
    def __init__(self):
        self._service = SimpleWeatherService()
    
    def get_temperature(self, city_name: str, unit: str = "celsius") -> float:
        data = self._service.fetch_weather(city_name)
        temp = data["temperature"]
        
        if unit.lower() == "fahrenheit":
            return (temp * 9/5) + 32
        return temp
    
    def get_condition(self, city_name: str) -> str:
        # Упрощенная логика определения условий
        data = self._service.fetch_weather(city_name)
        temp = data["temperature"]
        
        if temp > 25:
            return "Hot"
        elif temp > 15:
            return "Warm"
        else:
            return "Cool"
    
    def get_forecast(self, city_name: str, days: int = 3) -> list:
        forecast = []
        data = self._service.fetch_weather(city_name)
        
        for i in range(days):
            forecast.append({
                "city": city_name,
                "day": f"Day {i+1}",
                "temperature": data["temperature"] + i - 1,  # Простое изменение
                "condition": self.get_condition(city_name),
                "day_number": i + 1
            })
        
        return forecast


# Пример использования
def demo_adapter():
    print("\n" + "=" * 60)
    print("PATTERN: ADAPTER (Адаптер)")
    print("=" * 60)
    
    # Использование адаптера для ExternalWeatherService
    print("\n1. Адаптер для ExternalWeatherService:")
    weather_adapter = WeatherServiceAdapter()
    
    cities = ["Moscow", "London", "New York", "Unknown City"]
    
    for city in cities:
        print(f"\nПогода в {city}:")
        try:
            temp_c = weather_adapter.get_temperature(city, "celsius")
            temp_f = weather_adapter.get_temperature(city, "fahrenheit")
            condition = weather_adapter.get_condition(city)
            
            print(f"  Температура: {temp_c}°C ({temp_f}°F)")
            print(f"  Условия: {condition}")
            
            # Прогноз
            forecast = weather_adapter.get_forecast(city, 2)
            print(f"  Прогноз на {len(forecast)} дня:")
            for day in forecast:
                print(f"    {day['day']}: {day['temperature']}°C, {day['condition']}")
        except Exception as e:
            print(f"  Ошибка: {e}")
    
    # Использование адаптера для SimpleWeatherService
    print("\n\n2. Адаптер для SimpleWeatherService:")
    simple_adapter = SimpleWeatherAdapter()
    
    for city in ["Paris", "Tokyo"]:
        print(f"\nПогода в {city} (SimpleService):")
        temp_c = simple_adapter.get_temperature(city, "celsius")
        temp_f = simple_adapter.get_temperature(city, "fahrenheit")
        condition = simple_adapter.get_condition(city)
        
        print(f"  Температура: {temp_c}°C ({temp_f}°F)")
        print(f"  Условия: {condition}")
    
    # Демонстрация полиморфизма
    print("\n\n3. Полиморфизм с адаптерами:")
    services: list[WeatherService] = [weather_adapter, simple_adapter]
    
    for i, service in enumerate(services, 1):
        print(f"\nСервис {i}: {service.__class__.__name__}")
        temp = service.get_temperature("Moscow")
        condition = service.get_condition("Moscow")
        print(f"  Москва: {temp}°C, {condition}")
