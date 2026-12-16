#include <iostream>
#include <fstream>
#include <string>

void filterErrors(const std::string &filename)
{
    std::ifstream file(filename);
    if (!file.is_open())
    {
        std::cerr << "Файл " << filename << " не найден\n";
        return;
    }
    std::string line;
    int lineNum = 0;
    while (std::getline(file, line))
    {
        lineNum++;
        if (line.find("ERROR") != std::string::npos)
        {
            std::cout << "Строка " << lineNum << ": " << line << "\n";
        }
    }
}
int main()
{
    filterErrors("app.log");
    return 0;
}