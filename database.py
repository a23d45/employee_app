# Класс для работы с PostgreSQL

import psycopg2
from psycopg2.extras import execute_batch
from typing import List
from models import Employee
import config

class DatabaseHandler:
    """Обработчик базы данных для PostgreSQL"""
    
    def __init__(self):
        self.db_type = 'postgres'
    
    def get_connection(self):
        """Возвращает соединение с базой данных PostgreSQL"""

        return psycopg2.connect(
            host=config.PG_HOST,
            port=config.PG_PORT,
            dbname=config.PG_DB,
            user=config.PG_USER,
            password=config.PG_PASSWORD
        )
    
    def check_table_exists(self) -> bool:
        """Проверяет существование таблицы сотрудников"""

        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = %s
            );
        ''', (config.TABLE_NAME,))
            
        result = cursor.fetchone()
        conn.close()
        
        return result[0]
    
    def create_table(self) -> None:
        """Создает таблицу сотрудников, если она не существует"""

        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS {config.TABLE_NAME} (
                id SERIAL PRIMARY KEY,
                full_name TEXT NOT NULL,
                birth_date DATE NOT NULL,
                gender TEXT NOT NULL
            )
        ''')
            
        conn.commit()
        conn.close()
        print(f"Таблица '{config.TABLE_NAME}' создана успешно в PostgreSQL")
    
    def batch_insert_employees(self, employees: List[Employee]) -> None:
        """Вставляет несколько сотрудников пачкой в базу данных"""

        if not self.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует. Сначала запустите режим 1 для создания таблицы.")
            return
            
        conn = self.get_connection()
        cursor = conn.cursor()
        
        data = [(emp.full_name, emp.birth_date, emp.gender) for emp in employees]
        
        execute_batch(cursor,
            f"INSERT INTO {config.TABLE_NAME} (full_name, birth_date, gender) VALUES (%s, %s, %s)",
            data
        )
            
        conn.commit()
        conn.close()
    
    def get_unique_employees_sorted(self) -> List[tuple]:
        """Получает сотрудников с уникальными ФИО+дата, отсортированных по ФИО"""

        if not self.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует. Сначала запустите режим 1 для создания таблицы.")
            return []
            
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT DISTINCT full_name, birth_date, gender 
            FROM employees 
            ORDER BY full_name
        ''')
        
        results = cursor.fetchall()
        conn.close()
        return results
    
    def get_male_with_f_surname(self) -> List[tuple]:
        """Получает мужчин с фамилией, начинающейся на F"""
        
        if not self.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует. Сначала запустите режим 1 для создания таблицы.")
            return []
            
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM employees 
            WHERE gender = 'Male' AND full_name LIKE 'F%'
        ''')
        
        results = cursor.fetchall()
        conn.close()
        return results
    
    def create_index(self) -> None:
        """Создает индекс для оптимизации запросов"""

        if not self.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует. Сначала запустите режим 1 для создания таблицы.")
            return
            
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_gender_surname 
            ON employees(gender, full_name)
        ''')
        
        conn.commit()
        conn.close()
        print("Индекс создан успешно")
    
    def drop_index(self) -> None:
        """Удаляет индекс для очистки после тестирования"""

        if not self.check_table_exists():
            print("Ошибка: Таблица 'employees' не существует.")
            return
            
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DROP INDEX IF EXISTS idx_gender_surname')
        
        conn.commit()
        conn.close()
        print("Индекс удален успешно")