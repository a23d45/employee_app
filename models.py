# models.py
# Модели данных приложения

import datetime
from typing import List

class Employee:
    """Класс сотрудника с методами для работы с данными"""
    
    def __init__(self, full_name: str, birth_date, gender: str):
        self.full_name = full_name
        self.gender = gender
        
        # Обрабатываем birth_date, который может быть строкой или datetime.date
        if isinstance(birth_date, str):
            self.birth_date = datetime.datetime.strptime(birth_date, "%Y-%m-%d").date()
        else:
            self.birth_date = birth_date
    
    def calculate_age(self) -> int:
        """Рассчитывает полный возраст на основе даты рождения"""

        today = datetime.date.today()
        age = today.year - self.birth_date.year
        
        # Корректировка, если день рождения в этом году еще не наступил
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1
        
        return age
    
    def save_to_db(self, conn) -> None:
        """Сохраняет одного сотрудника в базу данных"""
        
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO employees (full_name, birth_date, gender) VALUES (%s, %s, %s)",
            (self.full_name, self.birth_date, self.gender)
        )
        conn.commit()

    def get_birth_date_as_string(self) -> str:
        """Возвращает дату рождения в формате строки YYYY-MM-DD"""
        return self.birth_date.strftime("%Y-%m-%d")