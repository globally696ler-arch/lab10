import random

NUMBERS_FILE = "numbers.txt"  # файл с исходными числами
RESULT_FILE = "result.txt"  # файл для результата


def create_numbers_file(count=10):
    """Создаёт numbers.txt со случайными числами (по одному в строке)."""
    # Режим 'w' — перезаписывает файл (создаёт заново)
    with open(NUMBERS_FILE, "w", encoding="utf-8") as f:
        for _ in range(count):
            # Случайное число от 1 до 100 с одним знаком после запятой
            number = round(random.uniform(1, 100), 1)
            f.write(f"{number}\n")  # записываем число + перевод строки


def process_numbers():
    """Читает numbers.txt, считает сумму и среднее, пишет в result.txt."""
    numbers = []

    # Открываем файл для чтения
    try:
        with open(NUMBERS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()  # убираем пробелы/переводы строк
                if line:  # пропускаем пустые строки
                    numbers.append(float(line))
    except FileNotFoundError:
        print("Файл numbers.txt не найден.")
        return

    # Если чисел нет — считать нечего
    if not numbers:
        print("Файл пуст, нет чисел для обработки.")
        return

    # Вычисления
    total = sum(numbers)  # сумма всех чисел
    average = total / len(numbers)  # среднее арифметическое

    # Записываем результат в новый файл (режим 'w' — создаёт/перезаписывает)
    with open(RESULT_FILE, "w", encoding="utf-8") as f:
        f.write(f"Сумма: {total:.2f}\n")
        f.write(f"Среднее: {average:.2f}\n")

    # Дублируем результат на экран для удобства
    print(f"Сумма: {total:.2f}")
    print(f"Среднее: {average:.2f}")
    print(f"Результат записан в {RESULT_FILE}")


if __name__ == "__main__":
    create_numbers_file()  # 1. создаём файл со случайными числами
    process_numbers()  # 2. обрабатываем и пишем результат
