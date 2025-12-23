# bridge.py
from abc import ABC, abstractmethod
from typing import List


# Implementor (Реализатор) - Интерфейс устройства
class Device(ABC):
    @abstractmethod
    def power_on(self) -> str:
        pass
    
    @abstractmethod
    def power_off(self) -> str:
        pass
    
    @abstractmethod
    def set_volume(self, level: int) -> str:
        pass
    
    @abstractmethod
    def get_info(self) -> dict:
        pass


# Concrete Implementors (Конкретные устройства)
class TV(Device):
    def __init__(self, brand: str, model: str):
        self._brand = brand
        self._model = model
        self._powered_on = False
        self._volume = 20
        self._channel = 1
    
    def power_on(self) -> str:
        self._powered_on = True
        return f"TV {self._brand} {self._model} включен"
    
    def power_off(self) -> str:
        self._powered_on = False
        return f"TV {self._brand} {self._model} выключен"
    
    def set_volume(self, level: int) -> str:
        if 0 <= level <= 100:
            self._volume = level
            return f"Громкость TV установлена на {level}"
        return "Некорректный уровень громкости"
    
    def get_info(self) -> dict:
        return {
            "type": "TV",
            "brand": self._brand,
            "model": self._model,
            "powered_on": self._powered_on,
            "volume": self._volume,
            "channel": self._channel
        }
    
    def change_channel(self, channel: int) -> str:
        if self._powered_on:
            self._channel = channel
            return f"Канал изменен на {channel}"
        return "Сначала включите TV"


class Radio(Device):
    def __init__(self, brand: str, has_cassette: bool = False):
        self._brand = brand
        self._has_cassette = has_cassette
        self._powered_on = False
        self._volume = 30
        self._frequency = 100.0
    
    def power_on(self) -> str:
        self._powered_on = True
        return f"Radio {self._brand} включен"
    
    def power_off(self) -> str:
        self._powered_on = False
        return f"Radio {self._brand} выключен"
    
    def set_volume(self, level: int) -> str:
        if 0 <= level <= 50:  # Радио имеет ограничение по громкости
            self._volume = level
            return f"Громкость Radio установлена на {level}"
        return "Некорректный уровень громкости для Radio"
    
    def get_info(self) -> dict:
        return {
            "type": "Radio",
            "brand": self._brand,
            "has_cassette": self._has_cassette,
            "powered_on": self._powered_on,
            "volume": self._volume,
            "frequency": self._frequency
        }
    
    def tune_frequency(self, frequency: float) -> str:
        if self._powered_on:
            self._frequency = frequency
            return f"Частота установлена на {frequency} FM"
        return "Сначала включите Radio"


class SmartSpeaker(Device):
    def __init__(self, name: str, voice_assistant: str = "Alexa"):
        self._name = name
        self._voice_assistant = voice_assistant
        self._powered_on = True  # Умные колонки всегда включены
        self._volume = 25
        self._playing = False
    
    def power_on(self) -> str:
        self._powered_on = True
        return f"{self._name} активирован"
    
    def power_off(self) -> str:
        self._powered_on = False
        return f"{self._name} деактивирован"
    
    def set_volume(self, level: int) -> str:
        if 0 <= level <= 100:
            self._volume = level
            return f"Громкость {self._name} установлена на {level}"
        return "Некорректный уровень громкости"
    
    def get_info(self) -> dict:
        return {
            "type": "SmartSpeaker",
            "name": self._name,
            "assistant": self._voice_assistant,
            "powered_on": self._powered_on,
            "volume": self._volume,
            "playing": self._playing
        }
    
    def play_music(self) -> str:
        if self._powered_on:
            self._playing = True
            return f"{self._name} воспроизводит музыку"
        return "Активируйте устройство"


# Abstraction (Абстракция) - Управление устройствами
class RemoteControl(ABC):
    def __init__(self, device: Device):
        self._device = device
    
    @abstractmethod
    def toggle_power(self) -> str:
        pass
    
    @abstractmethod
    def volume_up(self) -> str:
        pass
    
    @abstractmethod
    def volume_down(self) -> str:
        pass
    
    @abstractmethod
    def get_status(self) -> dict:
        pass


# Refined Abstractions (Расширенные абстракции)
class BasicRemoteControl(RemoteControl):
    def __init__(self, device: Device):
        super().__init__(device)
        self._powered_on = False
    
    def toggle_power(self) -> str:
        if self._powered_on:
            self._powered_on = False
            return self._device.power_off()
        else:
            self._powered_on = True
            return self._device.power_on()
    
    def volume_up(self) -> str:
        if self._powered_on:
            info = self._device.get_info()
            current_volume = info["volume"]
            return self._device.set_volume(current_volume + 5)
        return "Сначала включите устройство"
    
    def volume_down(self) -> str:
        if self._powered_on:
            info = self._device.get_info()
            current_volume = info["volume"]
            return self._device.set_volume(current_volume - 5)
        return "Сначала включите устройство"
    
    def get_status(self) -> dict:
        info = self._device.get_info()
        info["remote_type"] = "Basic Remote"
        info["remote_powered"] = self._powered_on
        return info


class AdvancedRemoteControl(RemoteControl):
    def __init__(self, device: Device):
        super().__init__(device)
        self._powered_on = False
        self._muted = False
        self._previous_volume = 20
    
    def toggle_power(self) -> str:
        if self._powered_on:
            self._powered_on = False
            return self._device.power_off()
        else:
            self._powered_on = True
            return self._device.power_on()
    
    def volume_up(self) -> str:
        if self._powered_on:
            info = self._device.get_info()
            current_volume = info["volume"]
            result = self._device.set_volume(current_volume + 2)
            if self._muted:
                self._muted = False
            return result
        return "Сначала включите устройство"
    
    def volume_down(self) -> str:
        if self._powered_on:
            info = self._device.get_info()
            current_volume = info["volume"]
            result = self._device.set_volume(current_volume - 2)
            if self._muted:
                self._muted = False
            return result
        return "Сначала включите устройство"
    
    def toggle_mute(self) -> str:
        if self._powered_on:
            if self._muted:
                self._muted = False
                return self._device.set_volume(self._previous_volume)
            else:
                info = self._device.get_info()
                self._previous_volume = info["volume"]
                self._muted = True
                return self._device.set_volume(0)
        return "Сначала включите устройство"
    
    def get_status(self) -> dict:
        info = self._device.get_info()
        info["remote_type"] = "Advanced Remote"
        info["remote_powered"] = self._powered_on
        info["muted"] = self._muted
        info["previous_volume"] = self._previous_volume if self._muted else None
        return info


class VoiceRemoteControl(RemoteControl):
    def __init__(self, device: Device, language: str = "Russian"):
        super().__init__(device)
        self._language = language
        self._powered_on = False
        self._voice_commands = {
            "включи": "power_on",
            "выключи": "power_off",
            "громче": "volume_up",
            "тише": "volume_down",
            "статус": "get_status"
        }
    
    def toggle_power(self) -> str:
        if self._powered_on:
            self._powered_on = False
            return f"Голосовая команда: {self._device.power_off()}"
        else:
            self._powered_on = True
            return f"Голосовая команда: {self._device.power_on()}"
    
    def volume_up(self) -> str:
        if self._powered_on:
            info = self._device.get_info()
            current_volume = info["volume"]
            return f"Голосовая команда: {self._device.set_volume(current_volume + 10)}"
        return "Сначала включите устройство"
    
    def volume_down(self) -> str:
        if self._powered_on:
            info = self._device.get_info()
            current_volume = info["volume"]
            return f"Голосовая команда: {self._device.set_volume(current_volume - 10)}"
        return "Сначала включите устройство"
    
    def execute_voice_command(self, command: str) -> str:
        command_lower = command.lower()
        
        for voice_cmd, method_name in self._voice_commands.items():
            if voice_cmd in command_lower:
                if method_name == "power_on":
                    return self.toggle_power() if not self._powered_on else "Устройство уже включено"
                elif method_name == "power_off":
                    return self.toggle_power() if self._powered_on else "Устройство уже выключено"
                elif method_name == "volume_up":
                    return self.volume_up()
                elif method_name == "volume_down":
                    return self.volume_down()
                elif method_name == "get_status":
                    status = self.get_status()
                    return f"Статус: {status}"
        
        return f"Неизвестная команда: {command}"
    
    def get_status(self) -> dict:
        info = self._device.get_info()
        info["remote_type"] = f"Voice Remote ({self._language})"
        info["remote_powered"] = self._powered_on
        info["voice_commands"] = list(self._voice_commands.keys())
        return info


# Пример использования
def demo_bridge():
    print("\n" + "=" * 60)
    print("PATTERN: BRIDGE (Мост)")
    print("=" * 60)
    
    # Создаем устройства
    devices = [
        TV("Samsung", "QLED 4K"),
        Radio("Sony", has_cassette=True),
        SmartSpeaker("Google Nest", "Google Assistant")
    ]
    
    device_names = ["Телевизор", "Радио", "Умная колонка"]
    
    # Тестируем разные пульты с разными устройствами
    print("\n1. Basic Remote Control с разными устройствами:")
    for i, (device, name) in enumerate(zip(devices, device_names), 1):
        print(f"\n{name}:")
        remote = BasicRemoteControl(device)
        
        # Включаем
        print(f"  {remote.toggle_power()}")
        
        # Увеличиваем громкость
        print(f"  {remote.volume_up()}")
        print(f"  {remote.volume_up()}")
        
        # Уменьшаем громкость
        print(f"  {remote.volume_down()}")
        
        # Получаем статус
        status = remote.get_status()
        print(f"  Статус: {status}")
        
        # Выключаем
        print(f"  {remote.toggle_power()}")
    
    print("\n\n2. Advanced Remote Control с телевизором:")
    tv = devices[0]
    advanced_remote = AdvancedRemoteControl(tv)
    
    print(f"  {advanced_remote.toggle_power()}")
    print(f"  {advanced_remote.volume_up()}")
    print(f"  {advanced_remote.volume_up()}")
    
    # Используем дополнительную функцию
    print(f"  {advanced_remote.toggle_mute()}")
    print(f"  Статус: {advanced_remote.get_status()}")
    print(f"  {advanced_remote.toggle_mute()}")
    print(f"  {advanced_remote.toggle_power()}")
    
    print("\n\n3. Voice Remote Control с умной колонкой:")
    speaker = devices[2]
    voice_remote = VoiceRemoteControl(speaker, "Russian")
    
    # Голосовые команды
    commands = [
        "включи устройство",
        "громче",
        "громче",
        "тише",
        "статус",
        "выключи устройство"
    ]
    
    for command in commands:
        print(f"  Команда: '{command}'")
        print(f"  Результат: {voice_remote.execute_voice_command(command)}")
    
    print("\n\n4. Демонстрация независимости абстракции и реализации:")
    print("Один и тот же пульт может управлять разными устройствами:")
    
    basic_remote = BasicRemoteControl(devices[0])  # TV
    print(f"\nBasic Remote + TV:")
    print(f"  {basic_remote.toggle_power()}")
    print(f"  {basic_remote.volume_up()}")
    
    # Меняем устройство (можно было бы сделать метод set_device)
    print(f"\nТот же Basic Remote с Radio (в реальном коде нужно было бы пересоздать):")
    basic_remote_radio = BasicRemoteControl(devices[1])  # Radio
    print(f"  {basic_remote_radio.toggle_power()}")
    print(f"  {basic_remote_radio.volume_up()}")
