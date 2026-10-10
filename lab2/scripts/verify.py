import os
import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LAB2_DIR = os.path.dirname(SCRIPT_DIR)
PROJECT_ROOT = os.path.dirname(LAB2_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
RESULTS_DIR = os.path.join(LAB2_DIR, 'results')

SIZES = [200, 400, 800, 1200, 1600, 2000]

def verify_all():
    all_ok = True
    print("VERIFICATION (Lab 2, 1 thread) \n - verify.py:14")
    for N in SIZES:
        file_A = os.path.join(DATA_DIR, f"matrix_A_{N}.txt")
        file_B = os.path.join(DATA_DIR, f"matrix_B_{N}.txt")
        # Проверяем результат для 1 потока
        file_cpp = os.path.join(RESULTS_DIR, f"result_cpp_{N}_1.txt")

        if not os.path.exists(file_cpp):
            print(f"[{N}x{N}] SKIPPED (file not found: {file_cpp}) - verify.py:22")
            all_ok = False
            continue

        A = np.loadtxt(file_A)
        B = np.loadtxt(file_B)
        C_expected = np.dot(A, B)
        C_actual = np.loadtxt(file_cpp)

        max_diff = np.max(np.abs(C_expected - C_actual))
        if np.allclose(C_expected, C_actual, rtol=1e-5, atol=1e-8):
            print(f"[{N}x{N}] [OK] max_diff = {max_diff:.2e} - verify.py:33")
        else:
            print(f"[{N}x{N}] [FAIL] max_diff = {max_diff:.2e} - verify.py:35")
            all_ok = False

    print("\n RESULT - verify.py:38")
    if all_ok:
        print("All checks passed! - verify.py:40")
    else:
        print("Some checks failed. - verify.py:42")

if __name__ == "__main__":
    verify_all()