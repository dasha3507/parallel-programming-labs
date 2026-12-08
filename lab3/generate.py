import numpy as np
import os

SIZES = [200, 400, 800, 1200, 1600, 2000]

def generate_and_save():
    if not os.path.exists('data'):
        os.makedirs('data')
        print("Папка 'data' создана.")

    for N in SIZES:
        print(f"Генерация матриц {N}x{N}...")

        A = np.random.randint(0, 10, size=(N, N))
        B = np.random.randint(0, 10, size=(N, N))

        with open(f'data/matrix_A_{N}.txt', 'w') as f:
            f.write(f"{N}\n")
            for row in A:
                f.write(" ".join(map(str, row)) + "\n")
                
        with open(f'data/matrix_B_{N}.txt', 'w') as f:
            f.write(f"{N}\n")
            for row in B:
                f.write(" ".join(map(str, row)) + "\n")

        print(f"> Сохранено: data/matrix_A_{N}.txt и data/matrix_B_{N}.txt")

    print("\nГотово! Все матрицы сгенерированы.")

if __name__ == "__main__":
    generate_and_save()