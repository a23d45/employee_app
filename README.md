# Приложение для управления базой данных сотрудников

## Описание

Консольное приложение на Python для работы с базой данных сотрудников на PostgreSQL. Приложение поддерживает создание таблиц, добавление записей, генерацию тестовых данных, тестирование производительности и оптимизацию запросов.

## Структура проекта

- `App.py` - Точка входа в приложение  
- `application_handler.py` - Основной обработчик приложения  
- `config.py` - Конфигурационные настройки  
- `database.py` - Работа с базой данных PostgreSQL  
- `data_generator.py` - Генератор тестовых данных  
- `models.py` - Модели данных  
- `requirements.txt` - Зависимости  
- `README.md` - Описание приложения


## Предварительные требования

### 1. Установка PostgreSQL

Для работы приложения требуется установленная и запущенная СУБД PostgreSQL.

### 2. Создание базы данных

Создайте базу данных с именем `employees` в PostgreSQL.

### 3. Настройка конфигурации

Отредактируйте файл `config.py` с вашими настройками подключения к PostgreSQL:

```python
# Настройки PostgreSQL
PG_HOST = 'localhost'      # Хост PostgreSQL
PG_PORT = 5432            # Порт PostgreSQL
PG_DB = 'employees'       # Название базы данных
PG_USER = 'postgres'      # Пользователь
PG_PASSWORD = '1234'  # Пароль PostgreSQL 
```
### 4. Установка зависимостей
Файл requirements.txt содержит Python-пакет psycopg2-binary для подключения к PostgreSQL. Установить его можно командой
```
pip install -r requirements.txt
```
## Режимы работы приложения

### Описание использования приложения
```
python App.py
```
![Описание использования приложения](screenshots/desc.png)

### Режим 1: Создание таблицы
```
python App.py 1
```
![Создание таблицы](screenshots/create_table.png)

### Режим 2: Добавление сотрудника
```
python App.py 2 "Ivanov Petr Sergeevich" 2009-07-12 Male
```
![Добавление сотрудника](screenshots/add_employee.png)

### Режим 3: Просмотр всех сотрудников
```
python App.py 3
```
![Просмотр всех сотрудников](screenshots/list_employees.png)

### Режим 4: Генерация тестовых данных
```
python App.py 4
```
![Генерация тестовых данных](screenshots/performance_test.png)

### Режим 5: Тест производительности
```
python App.py 5
```
![Тест производительности](screenshots/performance_test.png)

### Режим 6: Оптимизация и тестирование
```
python App.py 5
```
![Оптимизация и тестирование](screenshots/optimization.png)

## Оптимизации базы данных
Создан составной индекс для ускорения запросов с условиями по полу и фамилии:
```sql
CREATE INDEX IF NOT EXISTS idx_gender_surname ON employees (gender, full_name)
```

Запрос ищет по условию gender = 'Male' AND full_name LIKE 'F%'

Индекс (gender, full_name) позволяет быстро найти все записи с указанным полом, а затем отфильтровать по фамилии.