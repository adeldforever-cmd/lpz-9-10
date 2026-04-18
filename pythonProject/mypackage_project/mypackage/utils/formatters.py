"""
Модуль formatters - функции для форматирования вывода.
"""

def format_student_info(student):
    separator = "=" * 50
    info = f"""
{separator}
СТУДЕНТ: {student.get_full_name()}
{separator}
📚 ID: {student.student_id}
🎂 Возраст: {student.age}
📧 Email: {student.email if student.email else 'Не указан'}
📊 Средний балл: {student.get_average_grade():.2f}
{separator}
"""
    return info

def format_group_report(group):
    separator = "=" * 60
    report = f"""
{separator}
ОТЧЕТ ПО ГРУППЕ: {group.name}
{separator}
👨‍🏫 Куратор: {group.curator if group.curator else 'Не назначен'}
👥 Количество студентов: {group.get_students_count()}
📊 Средний балл группы: {group.get_group_average():.2f}

СПИСОК СТУДЕНТОВ:
"""
    for i, student in enumerate(group.students, 1):
        report += f"{i:2}. {student.get_full_name():20} | ID: {student.student_id} | Ср.балл: {student.get_average_grade():.2f}\n"
    report += separator
    return report

def print_colored(text, color="green"):
    colors = {
        "green": "\033[92m",
        "red": "\033[91m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "purple": "\033[95m",
        "cyan": "\033[96m",
        "reset": "\033[0m"
    }
    print(f"{colors.get(color, colors['reset'])}{text}{colors['reset']}")