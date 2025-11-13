# Обработчик приложения для работы с сотрудниками

import datetime
import time
from typing import List
from database import DatabaseHandler
from data_generator import DataGenerator
from models import Employee
import config

class ApplicationHandler:
    """Основной класс приложения для работы с сотрудниками"""
    
    def __init__(self):
        self.db_handler = DatabaseHandler()
        self.data_generator = DataGenerator()
    
    def run(self, args: List[str]) -> None:
        """Запускает приложение с переданными аргументами командной строки"""
        
        if len(args) < 2:
            self._print_usage()
            return
        
        mode = args[1]
        
        if mode == "1":
            self.mode_create_table()
        elif mode == "2":
            self.mode_create_employee(args[2:])
        elif mode == "3":
            self.mode_list_employees()
        elif mode == "4":
            self.mode_generate_data()
        elif mode == "5":
            self.mode_query_male_f_surname()
        elif mode == "6":
            self.mode_optimize_and_test()
        else:
            print(f"Неизвестный режим: {mode}")
    
    def _print_usage(self) -> None:
        """Выводит информацию об использовании приложения"""

        print("Использование: python App.py <режим> [аргументы]")
        print("Доступные режимы:")
        print("  1 - Создание таблицы сотрудников")
        print("  2 - Создание записи сотрудника")
        print("  3 - Вывод всех сотрудников")
        print("  4 - Генерация тестовых данных")
        print("  5 - Тест производительности запроса")
        print("  6 - Оптимизация и тест производительности")
    
    def mode_create_table(self) -> None:
        """Режим 1: Создание таблицы сотрудников"""

        self.db_handler.create_table()
    
    def mode_create_employee(self, args: List[str]) -> None:
        """Режим 2: Создание одной записи сотрудника"""

        if len(args) < 3:
            print("Использование: python App.py 2 \"ФИО\" ГГГГ-ММ-ДД Пол")
            return
        
        full_name, birth_date, gender = args[0], args[1], args[2]
        
        # Проверка формата даты
        try:
            datetime.datetime.strptime(birth_date, "%Y-%m-%d")
        except ValueError:
            print("Ошибка: Неверный формат даты. Используйте ГГГГ-ММ-ДД")
            return
        
        employee = Employee(full_name, birth_date, gender)
        
        # Проверка существования таблицы перед вставкой
        if not self.db_handler.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует. Сначала запустите режим 1 для создания таблицы.")
            return
            
        conn = self.db_handler.get_connection()
        employee.save_to_db(conn)
        conn.close()
        
        age = employee.calculate_age()
        print(f"Сотрудник создан: {full_name}, Дата рождения: {birth_date}, Пол: {gender}, Возраст: {age}")
    
    def mode_list_employees(self) -> None:
        """Режим 3: Вывод всех сотрудников с уникальными ФИО+дата"""
        
        employees_data = self.db_handler.get_unique_employees_sorted()
        
        if not employees_data:
            return
            
        print(f"{'ФИО':<30} {'Дата рождения':<12} {'Пол':<8} {'Возраст':<4}")
        print("-" * 60)
        
        for full_name, birth_date, gender in employees_data:
            # Создаем Employee с данными из БД (birth_date уже datetime.date)
            employee = Employee(full_name, birth_date, gender)
            age = employee.calculate_age()
            birth_date_str = employee.get_birth_date_as_string()
            print(f"{full_name:<30} {birth_date_str:<12} {gender:<8} {age:<4}")
    
    def mode_generate_data(self) -> None:
        """Режим 4: Генерация тестовых данных"""

        # Проверка существования таблицы перед генерацией данных
        if not self.db_handler.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует. Сначала запустите режим 1 для создания таблицы.")
            return
            
        print(f"Генерация {config.TOTAL_RECORDS} случайных сотрудников...")
        
        # Генерация пакетами
        total_batches = config.TOTAL_RECORDS // config.BATCH_SIZE
        
        for batch_num in range(total_batches):
            print(f"Генерация пакета {batch_num + 1}/{total_batches}...")
            employees = self.data_generator.generate_employees(config.BATCH_SIZE)
            self.db_handler.batch_insert_employees(employees)
        
        print(f"Генерация {config.SPECIAL_RECORDS} мужчин с фамилией на F...")
        f_employees = self.data_generator.generate_f_surname_males(config.SPECIAL_RECORDS)
        self.db_handler.batch_insert_employees(f_employees)
        
        print("Генерация данных завершена успешно")
    
    def mode_query_male_f_surname(self) -> None:
        """Режим 5: Запрос мужчин с фамилией на F и замер времени"""

        start_time = time.time()
        results = self.db_handler.get_male_with_f_surname()
        end_time = time.time()
        
        execution_time = (end_time - start_time) * 1000  # Перевод в миллисекунды
        
        print(f"Найдено {len(results)} мужчин с фамилией, начинающейся на 'F'")
        print(f"Время выполнения: {execution_time:.2f} мс")
    
    def mode_optimize_and_test(self) -> None:
        """Режим 6: Оптимизация базы данных, тест производительности и очистка"""
        
        # Проверка существования таблицы
        if not self.db_handler.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует. Сначала запустите режим 1 для создания таблицы.")
            return
        
        # Убедимся, что индекс удален перед началом теста
        self.db_handler.drop_index()
        
        print("Тестирование производительности ДО оптимизации...")
        start_time_before = time.time()
        results_before = self.db_handler.get_male_with_f_surname()
        end_time_before = time.time()
        time_before = (end_time_before - start_time_before) * 1000
        
        print("Создание индекса для оптимизации...")
        self.db_handler.create_index()
        
        print("Тестирование производительности ПОСЛЕ оптимизации...")
        start_time_after = time.time()
        results_after = self.db_handler.get_male_with_f_surname()
        end_time_after = time.time()
        time_after = (end_time_after - start_time_after) * 1000
        
        print("Удаление индекса после тестирования...")
        self.db_handler.drop_index()
        
        # Вывод результатов
        print("\n=== РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ ===")
        print(f"Результаты ДО оптимизации: {len(results_before)} записей, Время: {time_before:.2f} мс")
        print(f"Результаты ПОСЛЕ оптимизации: {len(results_after)} записей, Время: {time_after:.2f} мс")
        
        if time_after > 0:
            improvement = time_before / time_after
            print(f"Улучшение производительности: {improvement:.2f} раз")
        else:
            print("Улучшение производительности: невозможно вычислить")
        
        print("Индекс удален. База данных возвращена в исходное состояние.")