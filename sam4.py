# -*- coding: utf-8 -*-
"""
Фильтр лог-файла.
Читает исходный лог и записывает в новый файл
только строки, содержащие слово ERROR.

Тема: Файлы.
"""


def filter_errors(входной_файл, выходной_файл, слово="ERROR"):
    """Читает входной_файл и пишет в выходной_файл строки со словом ERROR."""
    найдено = 0
    всего = 0

    try:
        with open(входной_файл, "r", encoding="utf-8") as f_in, open(
            выходной_файл, "w", encoding="utf-8"
        ) as f_out:

            for строка in f_in:
                всего += 1
                if слово in строка:
                    f_out.write(строка)
                    найдено += 1

    except FileNotFoundError:
        print(f"❌ Файл '{входной_файл}' не найден!")
        return None

    print(f"✅ Готово: обработано {всего} строк, найдено {найдено} с '{слово}'")
    print(f"   Результат записан в '{выходной_файл}'")
    return найдено


def main():
    filter_errors("app1.log", "errors.log")


if __name__ == "__main__":
    main()
