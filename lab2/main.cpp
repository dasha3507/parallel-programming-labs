#include <iostream>
#include <fstream>
#include <vector>
#include <chrono>
#include <string>
#include <iomanip>
#include <omp.h>

using namespace std;
using namespace std::chrono;

vector<vector<double>> readMatrix(const string& filename, int N) {
    ifstream file(filename);
    if (!file.is_open()) {
        cerr << "ERROR: cannot open file " << filename << endl;
        exit(1);
    }
    vector<vector<double>> matrix(N, vector<double>(N));
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j)
            file >> matrix[i][j];
    return matrix;
}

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
    if (argc != 3) {
        cerr << "Usage: " << argv[0] << " <matrix_size> <num_threads>" << endl;
        return 1;
    }

    int N = stoi(argv[1]);
    int NUM_THREADS = stoi(argv[2]);

    // Устанавливаем количество потоков для OpenMP
    omp_set_num_threads(NUM_THREADS);

    string fileA = "../data/matrix_A_" + to_string(N) + ".txt";
    string fileB = "../data/matrix_B_" + to_string(N) + ".txt";
    string fileRes = "results/result_cpp_" + to_string(N) + "_" + to_string(NUM_THREADS) + ".txt";

    cout << "Matrix size: " << N << "x" << N << ", threads: " << NUM_THREADS << endl;

    auto A = readMatrix(fileA, N);
    auto B = readMatrix(fileB, N);
    vector<vector<double>> C(N, vector<double>(N, 0.0));

    auto start = high_resolution_clock::now();

    // OpenMP: распараллеливаем внешний цикл по i
    #pragma omp parallel for
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            double sum = 0.0;
            for (int k = 0; k < N; ++k) {
                sum += A[i][k] * B[k][j];
            }
            C[i][j] = sum;
        }
    }

    auto end = high_resolution_clock::now();
    duration<double> duration = end - start;

    cout << "Time: " << duration.count() << " sec." << endl;

    writeMatrix(fileRes, C, N);
    cout << "Result saved to " << fileRes << endl;

    return 0;
}