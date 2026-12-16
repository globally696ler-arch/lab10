#include <iostream>
#include <fstream>
#include <string>

// Функция для чтения файла и вывода строк, содержащих слово "ERROR"
void filterErrors(const std::string &filename)
{
    // Открываем файл для чтения
    std::ifstream file(filename);

    // Проверяем, удалось ли открыть файл
    if (!file.is_open())
    {
        // Если файл не открылся — выводим сообщение об ошибке в поток ошибок
        std::cerr << "Файл " << filename << " не найден\n";
        return; // Выходим из функции, так как читать нечего
    }

    std::string line; // Переменная для хранения текущей строки файла
    int lineNum = 0;  // Счётчик номера строки

    // Читаем файл построчно, пока не достигнем конца файла
    while (std::getline(file, line))
    {
        lineNum++; // Увеличиваем счётчик строк при каждом чтении

        // Проверяем, содержит ли строка подстроку "ERROR"
        if (line.find("ERROR") != std::string::npos)
        {
            // Если найдено — выводим номер строки и её содержимое
            std::cout << "Строка " << lineNum << ": " << line << "\n";
        }
    }
    // Файл автоматически закрывается при выходе из функции (деструктор ifstream)
}

int main()
{
    // Вызываем функцию фильтрации для файла "app.log"
    filterErrors("app.log");
    return 0;
}