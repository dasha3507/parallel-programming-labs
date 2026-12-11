import os
import numpy as np

def load_matrix(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    N = int(lines[0].strip())
    matrix = []
    for i in range(1, N + 1):
        matrix.append(list(map(int, lines[i].split())))
    return np.array(matrix, dtype=np.int64)

def verify(N, block_size):
    file_A = f"data/matrix_A_{N}.txt"
    file_B = f"data/matrix_B_{N}.txt"
    file_cpp = f"results/result_cuda_{N}_{block_size}.txt"
    
    if not (os.path.exists(file_A) and os.path.exists(file_B) and os.path.exists(file_cpp)):
        print(f"[{N}x{N}] Файлы не найдены (пропуск) - verify.py:19")
        return
        
    A = load_matrix(file_A)
    B = load_matrix(file_B)
    C_expected = np.dot(A, B)
    C_actual = load_matrix(file_cpp)
    
    if np.array_equal(C_expected, C_actual):
        print(f"[{N}x{N}, блок {block_size}x{block_size}] [OK] Совпадает с NumPy - verify.py:28")
    else:
        max_diff = np.max(np.abs(C_expected - C_actual))
        print(f"[{N}x{N}, блок {block_size}x{block_size}] [FAIL] Макс. разность = {max_diff} - verify.py:31")

if __name__ == "__main__":
    for N in [200, 400, 800]:
        for bs in [8, 16, 32]:
            verify(N, bs)