import csv
from collections import defaultdict

CSV_FILE = "grades.csv"


def create_sample_csv():
    """Создаёт пример CSV-файла с оценками (если его нет)."""
    rows = [
        ["ФИО", "Предмет", "Оценка"],
        ["Иванов Иван", "Математика", "5"],
        ["Иванов Иван", "Физика", "4"],
        ["Петрова Анна", "Математика", "5"],
        ["Петрова Анна", "Физика", "5"],
        ["Сидоров Пётр", "Математика", "3"],
        ["Сидоров Пётр", "Физика", "4"],
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def average_by_student():
    """Читает CSV и выводит средний балл каждого студента."""
    # defaultdict(list) — словарь: ФИО -> список оценок
    scores = defaultdict(list)

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
            # DictReader читает строки как словари по заголовкам
            reader = csv.DictReader(f)
            for row in reader:
                name = row["ФИО"].strip()
                grade = float(row["Оценка"])  # оценка как число
                scores[name].append(grade)
    except FileNotFoundError:
        print("Файл не найден.")
        return
    except (KeyError, ValueError) as e:
        print("Ошибка в формате данных:", e)
        return

    if not scores:
        print("Нет данных для обработки.")
        return

    print("Средний балл по студентам:")
    for name, grades in scores.items():
        avg = sum(grades) / len(grades)
        print(f"{name}: {avg:.2f}")


if __name__ == "__main__":
    create_sample_csv()  # создаём пример (можно убрать, если файл уже есть)
    average_by_student()
