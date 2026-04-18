"""
Модуль validators - функции для валидации данных.
"""
import re

def validate_email(email):
    if not email:
        return False, "Email не может быть пустым"
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True, "Email корректен"
    else:
        return False, "Некорректный формат email"

def validate_age(age):
    if not isinstance(age, (int, float)):
        return False, "Возраст должен быть числом"
    if age < 16:
        return False, "Студент должен быть старше 16 лет"
    if age > 100:
        return False, "Некорректный возраст"
    return True, "Возраст корректен"

def validate_grade(grade):
    if not isinstance(grade, (int, float)):
        return False, "Оценка должна быть числом"
    if grade < 2 or grade > 5:
        return False, "Оценка должна быть от 2 до 5"
    return True, "Оценка корректна"

def validate_name(name):
    if not name or not isinstance(name, str):
        return False, "Имя не может быть пустым"
    if len(name) < 2:
        return False, "Имя должно содержать минимум 2 символа"
    if not name.replace('-', '').replace(' ', '').isalpha():
        return False, "Имя должно содержать только буквы"
    return True, "Имя корректно"

# ✅ ЗАДАНИЕ 2: Функция validate_student_name
def validate_student_name(first_name, last_name):
    """
    Проверяет, что имя и фамилия студента корректны.

    Требования:
    - не пустые
    - начинаются с заглавной буквы
    - содержат только буквы (можно с дефисом)

    Args:
        first_name (str): Имя студента
        last_name (str): Фамилия студента

    Returns:
        tuple: (is_valid, error_message)
    """
    # Проверка 1: не пустые
    if not first_name or not first_name.strip():
        return False, "Имя не может быть пустым"

    if not last_name or not last_name.strip():
        return False, "Фамилия не может быть пустой"

    # Проверка 2: начинаются с заглавной буквы
    if not first_name[0].isupper():
        return False, "Имя должно начинаться с заглавной буквы"

    if not last_name[0].isupper():
        return False, "Фамилия должна начинаться с заглавной буквы"

    # Проверка 3: только буквы (можно с дефисом)
    def is_valid_name_part(name):
        for char in name:
            if not (char.isalpha() or char == '-'):
                return False
        return True

    if not is_valid_name_part(first_name):
        return False, "Имя должно содержать только буквы (можно с дефисом)"

    if not is_valid_name_part(last_name):
        return False, "Фамилия должна содержать только буквы (можно с дефисом)"

    return True, ""


# Тестирование задания 2
if __name__ == "__main__":
    test_cases = [
        ("Анна", "Иванова"),        # ✅
        ("Анна-Мария", "Петрова"),  # ✅
        ("", "Иванова"),             # ❌
        ("анна", "Иванова"),         # ❌
        ("Анна123", "Иванова"),      # ❌
    ]

    print("Тестирование validate_student_name:")
    for first, last in test_cases:
        valid, error = validate_student_name(first, last)
        status = "✅" if valid else "❌"
        print(f"{status} '{first}' '{last}': {error if not valid else 'OK'}")