#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <numeric>

// Функция читает файл, где в каждой строке: ФИО и оценка (последним словом)
void filterocen(const std::string &filename)
{
    std::ifstream file(filename);

    // Проверяем, удалось ли открыть файл
    if (!file.is_open())
    {
        std::cerr << "Не удалось открыть " << filename << "\n";
        return;
    }

    std::vector<double> grades;     // сюда складываем корректные оценки
    std::vector<std::string> names; // сюда — ФИО тех же студентов
    std::string line;

    // Читаем файл построчно
    while (std::getline(file, line))
    {
        std::stringstream ss(line);
        std::string word;
        std::string fullName;
        std::string lastWord;

        // Разбиваем строку на слова.
        // Последнее слово — оценка, все предыдущие — ФИО.
        while (ss >> word)
        {
            if (!lastWord.empty())
            {
                fullName += lastWord + " ";
            }
            lastWord = word;
        }

        // Пустая строка — пропускаем
        if (lastWord.empty())
            continue;

        try
        {
            // Пробуем перевести последнее слово в число
            double grade = std::stod(lastWord);

            // Проверяем, что оценка в допустимом диапазоне 1–5
            if (grade >= 1 && grade <= 5)
            {
                grades.push_back(grade);
                names.push_back(fullName);
            }
        }
        catch (...)
        {
            // Если последнее слово — не число, просто пропускаем строку
        }
    }

    // Если не нашли ни одной корректной оценки — сообщаем и выходим
    if (grades.empty())
    {
        std::cout << "Нет корректных оценок\n";
        return;
    }

    // Считаем сумму оценок и средний балл
    double sum = std::accumulate(grades.begin(), grades.end(), 0.0);
    std::cout << "Средний балл: " << sum / grades.size() << "\n";

    // Выводим ФИО отличников (оценка ровно 5)
    std::cout << "Отличники: ";
    for (size_t i = 0; i < grades.size(); ++i)
    {
        if (grades[i] == 5)
        {
            std::cout << names[i] << " ";
        }
    }
    std::cout << "\n";
}

int main()
{
    // Запускаем обработку файла
    filterocen("gr/elg.txt");
    return 0;
}