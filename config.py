# Конфигурационные константы приложения

# Настройки PostgreSQL
PG_HOST = 'localhost'
PG_PORT = 5432
PG_DB = 'employees'
PG_USER = 'postgres'
PG_PASSWORD = '1234'

# Общие настройки
TABLE_NAME = 'employees'
BATCH_SIZE = 100000
TOTAL_RECORDS = 1000000
SPECIAL_RECORDS = 100

# Данные для генерации имен
FIRST_NAMES_MALE = ["James", "John", "Robert", "Michael", "William", "David", "Richard", "Charles", "Joseph", "Thomas"]
FIRST_NAMES_FEMALE = ["Mary", "Patricia", "Linda", "Barbara", "Elizabeth", "Jennifer", "Maria", "Susan", "Margaret", "Dorothy"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
              "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"]
F_SURNAMES = ["Fisher", "Fletcher", "Ford", "Foster", "Fox", "Franklin", "Freeman", "French", "Frost", "Fuller"]