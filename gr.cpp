#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <numeric>

void filterocen(const std::string &filename)
{
    std::ifstream file(filename);
    if (!file.is_open())
    {
        std::cerr << "Не удалось открыть " << filename << "\n";
        return;
    }
    std::vector<double> grades;
    std::vector<std::string> names;
    std::string line;
    while (std::getline(file, line))
    {
        std::stringstream ss(line);
        std::string word;
        std::string fullName;
        std::string lastWord;
        while (ss >> word)
        {
            if (!lastWord.empty())
            {
                fullName += lastWord + " ";
            }
            lastWord = word;
        }
        if (lastWord.empty())
            continue;
        try
        {
            double grade = std::stod(lastWord);
            if (grade >= 1 && grade <= 5)
            {
                grades.push_back(grade);
                names.push_back(fullName);
            }
        }
        catch (...)
        {
        }
        if (grades.empty())
        {
            std::cout << "Нет корректных оценок\n";
            return;
        }
    }
    double sum = std::accumulate(grades.begin(), grades.end(), 0.0);
    std::cout << "Средний балл: " << sum / grades.size() << "\n";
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
    filterocen("elg.txt");
    return 0;
}