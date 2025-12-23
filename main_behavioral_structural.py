# main_behavioral_structural.py
"""
Демонстрация поведенческих и структурных паттернов проектирования
"""

from strategy import demo_strategy
from chain_of_responsibility import demo_chain_of_responsibility
from iterator import demo_iterator
from proxy import demo_proxy
from adapter import demo_adapter
from bridge import demo_bridge


def main():
    print("=" * 70)
    print("ПОВЕДЕНЧЕСКИЕ И СТРУКТУРНЫЕ ПАТТЕРНЫ ПРОЕКТИРОВАНИЯ")
    print("=" * 70)
    
    # Поведенческие паттерны
    print("\n" + "=" * 70)
    print("ПОВЕДЕНЧЕСКИЕ ПАТТЕРНЫ")
    print("=" * 70)
    
    demo_strategy()
    demo_chain_of_responsibility()
    demo_iterator()
    
    # Структурные паттерны
    print("\n" + "=" * 70)
    print("СТРУКТУРНЫЕ ПАТТЕРНЫ")
    print("=" * 70)
    
    demo_proxy()
    demo_adapter()
    demo_bridge()
    
    print("\n" + "=" * 70)
    print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА!")
    print("=" * 70)


if __name__ == "__main__":
    main()
