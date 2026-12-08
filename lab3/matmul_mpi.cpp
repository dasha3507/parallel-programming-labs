#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <iomanip>
#include <mpi.h>

using namespace std;

vector<vector<int>> readMatrix(const string& filename, int& N) {
    ifstream file(filename);
    if (!file.is_open()) {
        cerr << "ОШИБКА: Не удалось открыть файл " << filename << endl;
        MPI_Abort(MPI_COMM_WORLD, 1);
    }
    
    file >> N;
    vector<vector<int>> matrix(N, vector<int>(N));
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j)
            file >> matrix[i][j];
    return matrix;
}

void writeMatrix(const string& filename, const vector<vector<int>>& matrix, int N) {
    ofstream file(filename);
    file << N << "\n"; 
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            file << matrix[i][j] << " ";
        }
        file << "\n";
    }
}

int main(int argc, char* argv[]) {
    MPI_Init(&argc, &argv);
    int rank, size;
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (argc != 2) {
        if (rank == 0) cerr << "Использование: " << argv[0] << " <N>" << endl;
        MPI_Finalize();
        return 1;
    }

    int N = stoi(argv[1]);
    string fileA = "data/matrix_A_" + to_string(N) + ".txt";
    string fileB = "data/matrix_B_" + to_string(N) + ".txt";
    string fileRes = "results/result_mpi_" + to_string(N) + ".txt";

    vector<vector<int>> A, B, C;
    vector<int> flat_A, flat_B, flat_C;
    
    if (rank == 0) {
        A = readMatrix(fileA, N);
        B = readMatrix(fileB, N);
        C.resize(N, vector<int>(N, 0));
       
        flat_A.resize(N * N);
        flat_B.resize(N * N);
        flat_C.resize(N * N, 0);
        for (int i = 0; i < N; ++i) {
            for (int j = 0; j < N; ++j) {
                flat_A[i * N + j] = A[i][j];
                flat_B[i * N + j] = B[i][j];
            }
        }
    }

    MPI_Bcast(&N, 1, MPI_INT, 0, MPI_COMM_WORLD);
    
    flat_B.resize(N * N);
    MPI_Bcast(flat_B.data(), N * N, MPI_INT, 0, MPI_COMM_WORLD);

    if (N % size != 0) {
        if (rank == 0) cout << "Ошибка: размер матрицы " << N << " не делится на число процессов " << size << endl;
        MPI_Finalize();
        return 1;
    }

    int rows_per_proc = N / size;
    vector<int> local_A(rows_per_proc * N);
    vector<int> local_C(rows_per_proc * N, 0);

    MPI_Barrier(MPI_COMM_WORLD);
    double start_time = MPI_Wtime();

    MPI_Scatter(flat_A.data(), rows_per_proc * N, MPI_INT,
                local_A.data(), rows_per_proc * N, MPI_INT,
                0, MPI_COMM_WORLD);

    for (int i = 0; i < rows_per_proc; ++i) {
        for (int j = 0; j < N; ++j) {
            long long sum = 0;
            for (int k = 0; k < N; ++k) {
                sum += static_cast<long long>(local_A[i * N + k]) * flat_B[k * N + j];
            }
            local_C[i * N + j] = static_cast<int>(sum);
        }
    }

    MPI_Gather(local_C.data(), rows_per_proc * N, MPI_INT,
               flat_C.data(), rows_per_proc * N, MPI_INT,
               0, MPI_COMM_WORLD);

    double end_time = MPI_Wtime();

    if (rank == 0) {
        cout << "Время выполнения: " << fixed << setprecision(4) << (end_time - start_time) << " секунд." << endl;
        
        for (int i = 0; i < N; ++i)
            for (int j = 0; j < N; ++j)
                C[i][j] = flat_C[i * N + j];
                
        writeMatrix(fileRes, C, N);
        cout << "Результат сохранен в " << fileRes << endl;
        cout << "TIME_CSV:" << N << "," << size << "," << (end_time - start_time) << endl;
    }

    MPI_Finalize();
    return 0;
}