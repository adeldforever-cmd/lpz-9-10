import sys
print("Python:", sys.executable)
print("Текущая папка:", sys.path[0])

try:
    import mypackage
    print("✅ mypackage найден! Версия:", mypackage.__version__)
    print("Доступно:", mypackage.__all__)
except ImportError as e:
    print("❌ Ошибка импорта mypackage:", e)

# Проверка импорта Student
try:
    from mypackage.models.student import Student
    print("✅ Student импортирован")
except ImportError as e:
    print("❌ Student не импортирован:", e)

# Проверка импорта validators
try:
    from mypackage.utils.validators import validate_email, validate_student_name
    print("✅ validators импортированы")
except ImportError as e:
    print("❌ validators не импортированы:", e)

# Проверка импорта APIClient
try:
    from mypackage.api.client import APIClient
    print("✅ APIClient импортирован")
except ImportError as e:
    print("❌ APIClient не импортирован:", e)

print("\nПроверка завершена!")