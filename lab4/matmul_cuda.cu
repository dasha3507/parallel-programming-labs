#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <iomanip>
#include <chrono>
#include <cuda_runtime.h>

using namespace std;

__global__ void matrixMulKernel(const int* A, const int* B, int* C, int N) {
    int row = blockIdx.y * blockDim.y + threadIdx.y;
    int col = blockIdx.x * blockDim.x + threadIdx.x;

    if (row < N && col < N) {
        int sum = 0;
        for (int k = 0; k < N; ++k) {
            sum += A[row * N + k] * B[k * N + col];
        }
        C[row * N + col] = sum;
    }
}

vector<int> readFlatMatrix(const string& filename, int& N) {
    ifstream file(filename);
    if (!file.is_open()) {
        cerr << "ОШИБКА: Не удалось открыть файл " << filename << endl;
        exit(1);
    }
    
    file >> N;
    vector<int> matrix(N * N);
    for (int i = 0; i < N * N; ++i) {
        file >> matrix[i];
    }
    return matrix;
}

void writeFlatMatrix(const string& filename, const vector<int>& matrix, int N) {
    ofstream file(filename);
    file << N << "\n";
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            file << matrix[i * N + j] << " ";
        }
        file << "\n";
    }
}

int main(int argc, char* argv[]) {
    if (argc < 4) {
        cerr << "Использование: " << argv[0] << " <file_A> <file_B> <file_result> [block_size]" << endl;
        return 1;
    }

    string fileA = argv[1];
    string fileB = argv[2];
    string fileRes = argv[3];
    
    int block_size = 16;
    if (argc >= 5) {
        block_size = stoi(argv[4]);
    }

    int N = 0;
    vector<int> h_A = readFlatMatrix(fileA, N);
    vector<int> h_B = readFlatMatrix(fileB, N);
    vector<int> h_C(N * N, 0);

    size_t bytes = N * N * sizeof(int);

    int *d_A, *d_B, *d_C;
    cudaMalloc(&d_A, bytes);
    cudaMalloc(&d_B, bytes);
    cudaMalloc(&d_C, bytes);

    cudaMemcpy(d_A, h_A.data(), bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(d_B, h_B.data(), bytes, cudaMemcpyHostToDevice);

    dim3 threadsPerBlock(block_size, block_size);
    dim3 blocksPerGrid((N + block_size - 1) / block_size, (N + block_size - 1) / block_size);

    cout << "Размер матрицы: " << N << "x" << N << endl;
    cout << "Конфигурация сетки: блок " << block_size << "x" << block_size << endl;

    auto start = chrono::high_resolution_clock::now();

    matrixMulKernel<<<blocksPerGrid, threadsPerBlock>>>(d_A, d_B, d_C, N);
    cudaDeviceSynchronize();

    auto end = chrono::high_resolution_clock::now();
    chrono::duration<double> duration = end - start;

    cudaMemcpy(h_C.data(), d_C, bytes, cudaMemcpyDeviceToHost);

    cout << "Время выполнения: " << fixed << setprecision(4) << duration.count() << " секунд." << endl;

    writeFlatMatrix(fileRes, h_C, N);
    cout << "Результат сохранен в " << fileRes << endl;

    cout << "RESULT_CSV:" << N << "," << block_size << "," << duration.count() << endl;

    cudaFree(d_A);
    cudaFree(d_B);
    cudaFree(d_C);

    return 0;
}