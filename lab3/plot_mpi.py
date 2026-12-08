import matplotlib.pyplot as plt
import os

if not os.path.exists('results'):
    os.makedirs('results')

data = {
    200:  {1: 0.0089, 2: 0.0052, 4: 0.0023, 8: 0.0020},
    400:  {1: 0.0746, 2: 0.0374, 4: 0.0186, 8: 0.0212},
    800:  {1: 3.0689, 2: 1.5393, 4: 0.7775, 8: 0.3879},
    1200: {1: 3.0263, 2: 1.5176, 4: 2.6268, 8: 1.3362},
    1600: {1: 16.5616, 2: 4.6518, 4: 2.8410, 8: 2.7298},
    2000: {1: 17.2401, 2: 8.8169, 4: 4.6698, 8: 2.3952}
}

sizes = [200, 400, 800, 1200, 1600, 2000]
procs = [1, 2, 4, 8]

plt.figure(figsize=(10, 6))
for N in sizes:
    times = [data[N][p] for p in procs]
    plt.plot(procs, times, marker='o', label=f'N={N}')

plt.title('Время выполнения от количества процессов (MPI)')
plt.xlabel('Количество процессов')
plt.ylabel('Время (сек)')
plt.xticks(procs)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.savefig('results/graph_time_mpi.png', dpi=150)
print("Сохранен график времени: results/graph_time_mpi.png - plot_mpi.py:31")

plt.figure(figsize=(10, 6))
for N in sizes:
    t1 = data[N][1] 
    speedups = [t1 / data[N][p] for p in procs]
    plt.plot(procs, speedups, marker='s', label=f'N={N}')

plt.plot(procs, procs, 'k--', label='Идеальное ускорение')

plt.title('Ускорение от количества процессов (MPI)')
plt.xlabel('Количество процессов')
plt.ylabel('Ускорение (S = T1 / Tn)')
plt.xticks(procs)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.savefig('results/graph_speedup_mpi.png', dpi=150)
print("Сохранен график ускорения: results/graph_speedup_mpi.png - plot_mpi.py:48")

print("Готово! Графики лежат в папке results. - plot_mpi.py:50")