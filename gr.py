"""
Журнал успеваемости: загрузка данных, расчёт статистики и вывод отчёта.
"""

import csv

# ---------- ЛОГИКА ----------


def load_grades(filename: str) -> list[dict]:
    """Загружает список студентов с оценками из CSV-файла."""
    students = []
    # открываем файл и читаем как таблицу с заголовками
    with open(filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # берём ФИО и оценку, оценку переводим в число
            students.append({"name": row["ФИО"].strip(), "grade": int(row["Оценка"])})
    return students


def average_grade(students: list[dict]) -> float:
    """Вычисляет средний балл группы."""
    # защита от пустого списка — иначе деление на 0
    if not students:
        return 0.0
    # сумма всех оценок / количество студентов
    return sum(s["grade"] for s in students) / len(students)


def excellent_students(students: list[dict], threshold: int = 5) -> list[str]:
    """Возвращает список ФИО отличников (оценка >= threshold)."""
    # отбираем только тех, у кого оценка не ниже порога (по умолчанию 5)
    return [s["name"] for s in students if s["grade"] >= threshold]


def print_report(students: list[dict], avg: float, excellent: list[str]) -> None:
    """Печатает итоговый отчёт в консоль."""
    # шапка отчёта
    print("=" * 50)
    print("ЖУРНАЛ УСПЕВАЕМОСТИ — ОТЧЁТ")
    print("=" * 50)

    # сколько всего студентов
    print(f"\nВсего студентов: {len(students)}")

    # нумерованный список студентов с оценками
    print("\nСписок студентов:")
    for i, s in enumerate(students, start=1):
        print(f"  {i:2}. {s['name']} — {s['grade']}")

    # средний балл с двумя знаками после запятой
    print(f"\nСредний балл группы: {avg:.2f}")

    # список отличников (или сообщение, что их нет)
    print(f"\nОтличники (оценка 5): {len(excellent)} чел.")
    if excellent:
        for name in excellent:
            print(f"  ★ {name}")
    else:
        print("  Отличников нет.")

    print("=" * 50)


# ---------- ТОЧКА ВХОДА ----------


def main():
    filename = "grades1.csv"  # имя вашего файла с данными

    # 1. Загружаем студентов из файла
    students = load_grades(filename)
    if not students:
        print("Файл с данными пуст или не найден.")
        return

    # 2. Считаем средний балл и находим отличников
    avg = average_grade(students)
    excellent = excellent_students(students)

    # 3. Выводим итоговый отчёт
    print_report(students, avg, excellent)


if __name__ == "__main__":
    main()
