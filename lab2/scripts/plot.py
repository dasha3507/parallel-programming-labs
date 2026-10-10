import os
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LAB2_DIR = os.path.dirname(SCRIPT_DIR)
RESULTS_CSV = os.path.join(LAB2_DIR, 'results.csv')
OUTPUT_FILE = os.path.join(LAB2_DIR, 'results', 'graph.png')

# Читаем CSV
data = {}
with open(RESULTS_CSV, 'r', encoding='utf-8') as f:
    reader = csv.reader(f, delimiter=';')
    next(reader)
    for row in reader:
        N, T, t = int(row[0]), int(row[1]), float(row[2])
        if N not in data:
            data[N] = {}
        data[N][T] = t

sizes = sorted(data.keys())
threads = sorted(data[sizes[0]].keys())

# График 1: Время vs потоки
fig, axes = plt.subplots(1, 3, figsize=(20, 6))

for N in sizes:
    times = [data[N][T] for T in threads]
    axes[0].plot(threads, times, marker='o', label=f'N={N}')

axes[0].set_title('Time vs Threads')
axes[0].set_xlabel('Number of threads')
axes[0].set_ylabel('Time (sec)')
axes[0].set_yscale('log')
axes[0].grid(True, linestyle='--', alpha=0.7)
axes[0].legend()

# График 2: Ускорение (Speedup) = T(1) / T(T)
for N in sizes:
    t1 = data[N][1]
    speedups = [t1 / data[N][T] for T in threads]
    axes[1].plot(threads, speedups, marker='o', label=f'N={N}')

# Идеальное ускорение
axes[1].plot(threads, threads, '--', color='gray', label='Ideal')

axes[1].set_title('Speedup vs Threads')
axes[1].set_xlabel('Number of threads')
axes[1].set_ylabel('Speedup (T1 / Tn)')
axes[1].grid(True, linestyle='--', alpha=0.7)
axes[1].legend()

# График 3: Эффективность = Speedup / threads
for N in sizes:
    t1 = data[N][1]
    efficiency = [(t1 / data[N][T]) / T for T in threads]
    axes[2].plot(threads, efficiency, marker='o', label=f'N={N}')

axes[2].set_title('Efficiency vs Threads')
axes[2].set_xlabel('Number of threads')
axes[2].set_ylabel('Efficiency (Speedup / Threads)')
axes[2].grid(True, linestyle='--', alpha=0.7)
axes[2].legend()

plt.tight_layout()
plt.savefig(OUTPUT_FILE, dpi=150)
print(f"SUCCESS: Graph saved to {OUTPUT_FILE} - plot.py:69")