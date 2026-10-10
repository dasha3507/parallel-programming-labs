import os
import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LAB1_DIR = os.path.dirname(SCRIPT_DIR)
PROJECT_ROOT = os.path.dirname(LAB1_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')

SIZES = [200, 400, 800, 1200, 1600, 2000]

def generate_and_save():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print("Folder 'data' created. - generate.py:14")
    else:
        print("Folder 'data' already exists. - generate.py:16")

    for N in SIZES:
        print(f"Generating matrices {N}x{N}... - generate.py:19")
        A = np.random.rand(N, N)
        B = np.random.rand(N, N)
        np.savetxt(os.path.join(DATA_DIR, f'matrix_A_{N}.txt'), A, fmt='%.6f')
        np.savetxt(os.path.join(DATA_DIR, f'matrix_B_{N}.txt'), B, fmt='%.6f')
        print(f"> Saved: matrix_A_{N}.txt and matrix_B_{N}.txt - generate.py:24")

    print("\nDone! All matrices generated. - generate.py:26")

if __name__ == "__main__":
    generate_and_save()