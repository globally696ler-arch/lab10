#include <iostream>
#include <fstream>
#include <vector>
#include <numeric>
#include <algorithm>

int main()
{
    // Открываем файл "numbers.txt" для чтения
    std::ifstream file("numbers.txt");

    // Если файл не удалось открыть — завершаем программу с кодом ошибки 1
    if (!file.is_open())
        return 1;

    std::vector<double> numbers; // Вектор для хранения считанных чисел
    double num;                  // Переменная для текущего числа

    // Читаем числа из файла, пропуская пробелы и переводы строк
    while (file >> num)
    {                           // Читаем числа, пропуская пробелы и переводы строк
        numbers.push_back(num); // Добавляем число в конец вектора
    }

    // Если файл пуст или не содержит чисел — завершаем с ошибкой
    if (numbers.empty())
        return 1;

    // Вычисляем сумму всех чисел (начальное значение 0.0)
    double sum = std::accumulate(numbers.begin(), numbers.end(), 0.0);

    // Вычисляем среднее арифметическое: сумма / количество
    double avg = sum / numbers.size();

    // Находим максимальное значение и разыменовываем итератор
    double maxVal = *std::max_element(numbers.begin(), numbers.end());

    std::cout << "Сумма: " << sum << "\n";
    std::cout << "Среднее: " << avg << "\n";
    std::cout << "Максимум: " << maxVal << "\n";

    return 0;
}