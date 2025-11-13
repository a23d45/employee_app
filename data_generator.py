# Генератор тестовых данных

import random
from typing import List
from models import Employee
import config

class DataGenerator:
    """Класс для генерации тестовых данных сотрудников"""
    
    @staticmethod
    def generate_random_name(gender: str) -> str:
        """Генерирует случайное английское имя в зависимости от пола"""
        
        if gender == "Male":
            first_name = random.choice(config.FIRST_NAMES_MALE)
        else:
            first_name = random.choice(config.FIRST_NAMES_FEMALE)
            
        last_name = random.choice(config.LAST_NAMES)
        middle_name = random.choice(config.FIRST_NAMES_MALE + config.FIRST_NAMES_FEMALE)
        
        return f"{last_name} {first_name} {middle_name}"
    
    @staticmethod
    def generate_random_date(start_year: int = 1950, end_year: int = 2000) -> str:
        """Генерирует случайную дату в формате ГГГГ-ММ-ДД"""

        year = random.randint(start_year, end_year)
        month = random.randint(1, 12)
        day = random.randint(1, 28)
        return f"{year:04d}-{month:02d}-{day:02d}"
    
    @staticmethod
    def generate_employees(count: int) -> List[Employee]:
        """Генерирует случайных сотрудников с относительно равномерным распределением пола"""
        
        employees = []
        for i in range(count):
            gender = "Male" if i % 2 == 0 else "Female"
            full_name = DataGenerator.generate_random_name(gender)
            birth_date = DataGenerator.generate_random_date()
            employees.append(Employee(full_name, birth_date, gender))
        return employees
    
    @staticmethod
    def generate_f_surname_males(count: int) -> List[Employee]:
        """Генерирует мужчин с фамилией на F"""
        
        employees = []
        for _ in range(count):
            first_name = random.choice(config.FIRST_NAMES_MALE)
            middle_name = random.choice(config.FIRST_NAMES_MALE)
            full_name = f"{random.choice(config.F_SURNAMES)} {first_name} {middle_name}"
            birth_date = DataGenerator.generate_random_date()
            employees.append(Employee(full_name, birth_date, "Male"))
        return employees