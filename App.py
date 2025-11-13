# Точка входа в приложение

import sys
from application_handler import ApplicationHandler


if __name__ == "__main__":
    app = ApplicationHandler()
    app.run(sys.argv)