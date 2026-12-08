import os
import numpy as np

SIZES = [200, 400, 800, 1200, 1600, 2000]

def load_matrix(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    N = int(lines[0].strip())
    matrix = []
    for i in range(1, N + 1):
        matrix.append(list(map(int, lines[i].split())))
    return np.array(matrix, dtype=np.int64)

def verify_all():
    print("ВЕРИФИКАЦИЯ MPI - verify.py:16")
    for N in SIZES:
        file_A = f"data/matrix_A_{N}.txt"
        file_B = f"data/matrix_B_{N}.txt"
        file_cpp = f"results/result_mpi_{N}.txt"
        
        if not (os.path.exists(file_A) and os.path.exists(file_B) and os.path.exists(file_cpp)):
            print(f"[{N}x{N}] Файлы не найдены (пропуск) - verify.py:23")
            continue
            
        A = load_matrix(file_A)
        B = load_matrix(file_B)
        C_expected = np.dot(A, B)
        C_actual = load_matrix(file_cpp)
        
        max_diff = np.max(np.abs(C_expected - C_actual))
        if np.allclose(C_expected, C_actual, rtol=1e-5, atol=1e-8):
            print(f"[{N}x{N}] [OK] Макс. разность = {max_diff:.2e} - verify.py:33")
        else:
            print(f"[{N}x{N}] [FAIL] Макс. разность = {max_diff:.2e} - verify.py:35")

if __name__ == "__main__":
    verify_all()