#include <iostream>
#include <fstream>
#include <vector>
#include <chrono>
#include <string>
#include <iomanip>

using namespace std;
using namespace std::chrono;

// Функция чтения матрицы из файла
vector<vector<double>> readMatrix(const string& filename, int N) {
    ifstream file(filename);
    if (!file.is_open()) {
        cerr << "ОШИБКА: Не удалось открыть файл " << filename << endl;
        exit(1);
    }
    vector<vector<double>> matrix(N, vector<double>(N));
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j)
            file >> matrix[i][j];
    return matrix;
}

// Функция записи матрицы в файл
void writeMatrix(const string& filename, const vector<vector<double>>& matrix, int N) {
    ofstream file(filename);
    file << fixed << setprecision(6);
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            file << matrix[i][j] << " ";
        }
        file << "\n";
    }
}

int main(int argc, char* argv[]) {
    if (argc != 2) {
        cerr << "Использование: " << argv[0] << " <размер_матрицы>" << endl;
        return 1;
    }
    
    int N = stoi(argv[1]);
    string fileA = "data/matrix_A_" + to_string(N) + ".txt";
    string fileB = "data/matrix_B_" + to_string(N) + ".txt";
    string fileRes = "results/result_cpp_" + to_string(N) + ".txt";

    cout << "Обработка матрицы размером " << N << "x" << N << "..." << endl;
    
    // Загрузка данных
    auto A = readMatrix(fileA, N);
    auto B = readMatrix(fileB, N);
    vector<vector<double>> C(N, vector<double>(N, 0.0));

    // ЗАМЕР ВРЕМЕНИ - начало
    auto start = high_resolution_clock::now();

    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            for (int k = 0; k < N; ++k) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }

    // ЗАМЕР ВРЕМЕНИ - конец
    auto end = high_resolution_clock::now();
    duration<double> duration = end - start;

    cout << "Время выполнения: " << duration.count() << " секунд." << endl;
    
    // Сохранение результата
    writeMatrix(fileRes, C, N);
    cout << "Результат сохранен в " << fileRes << endl;

    return 0;
}