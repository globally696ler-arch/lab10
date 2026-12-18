"""
Журнал успеваемости: загрузка данных, расчёт статистики и вывод отчёта.
"""

import csv
import os

# ---------- ЛОГИКА ----------


def load_grades(filename: str) -> list[dict]:
    """Загружает список студентов с оценками из CSV-файла."""
    students = []

    # проверяем, существует ли файл
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Файл '{filename}' не найден.")

    # открываем файл и читаем как таблицу с заголовками
    with open(filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # проверяем, что в файле есть нужные колонки
        if reader.fieldnames is None or "ФИО" not in reader.fieldnames or "Оценка" not in reader.fieldnames:
            raise ValueError("В файле должны быть колонки 'ФИО' и 'Оценка'.")

        for row_num, row in enumerate(reader, start=2):  # строка 2 — первая с данными
            name = (row.get("ФИО") or "").strip()
            grade_raw = (row.get("Оценка") or "").strip()

            # пропускаем пустые строки
            if not name and not grade_raw:
                continue

            # проверяем ФИО
            if not name:
                raise ValueError(f"Строка {row_num}: пустое ФИО.")

            # заменяем запятую на точку (на случай "4,5") и переводим в число
            grade_raw = grade_raw.replace(",", ".")
            try:
                grade = float(grade_raw)
            except ValueError:
                raise ValueError(
                    f"Строка {row_num}: оценка '{grade_raw}' не является числом."
                )

            # проверяем диапазон оценки
            if not (1 <= grade <= 5):
                raise ValueError(
                    f"Строка {row_num}: оценка {grade} вне диапазона 1–5."
                )

            students.append({"name": name, "grade": grade})

    return students


def average_grade(students: list[dict]) -> float:
    """Вычисляет средний балл группы."""
    # защита от пустого списка — иначе деление на 0
    if not students:
        return 0.0
    # сумма всех оценок / количество студентов
    return sum(s["grade"] for s in students) / len(students)


def excellent_students(students: list[dict], threshold: float = 5) -> list[str]:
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
        print(f"  {i:2}. {s['name']} — {s['grade']:g}")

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

    try:
        # 1. Загружаем студентов из файла
        students = load_grades(filename)
        if not students:
            print("Файл с данными пуст.")
            return

        # 2. Считаем средний балл и находим отличников
        avg = average_grade(students)
        excellent = excellent_students(students)

        # 3. Выводим итоговый отчёт
        print_report(students, avg, excellent)

    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
    except ValueError as e:
        print(f"Ошибка в данных: {e}")
    except UnicodeDecodeError:
        print("Ошибка: файл не в кодировке UTF-8. Сохраните его как UTF-8.")
    except PermissionError:
        print(f"Ошибка: нет доступа к файлу '{filename}'.")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")


if __name__ == "__main__":
    main()