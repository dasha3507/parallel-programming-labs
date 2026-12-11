import matplotlib.pyplot as plt
import csv

data = {8: [], 16: [], 32: []}
sizes = []

with open('results.csv', 'r') as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if len(row) == 3:
            N = int(row[0])
            bs = int(row[1])
            t = float(row[2])
            if N not in sizes:
                sizes.append(N)
            data[bs].append(t)

plt.figure(figsize=(10, 6))

plt.plot(sizes, data[8], marker='o', label='Блок 8x8', color='blue')
plt.plot(sizes, data[16], marker='s', label='Блок 16x16', color='green')
plt.plot(sizes, data[32], marker='^', label='Блок 32x32', color='red')

plt.title('Время выполнения умножения матриц на GPU (CUDA)')
plt.xlabel('Размер матрицы (N)')
plt.ylabel('Время (сек)')
plt.xticks(sizes)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

plt.savefig('results/graph_time_cuda.png', dpi=150)
print("График успешно сохранен в results/graph_time_cuda.png - plot.py:33")