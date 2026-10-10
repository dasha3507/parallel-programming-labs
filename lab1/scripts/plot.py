import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LAB1_DIR = os.path.dirname(SCRIPT_DIR)
OUTPUT_FILE = os.path.join(LAB1_DIR, 'results', 'graph.png')

sizes = [200, 400, 800, 1200, 1600, 2000]
times = [0.0820618, 0.660717, 5.25674, 20.6537, 56.0251, 124.097]
gflops = [(2 * N**3) / (t * 1e9) for N, t in zip(sizes, times)]

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].plot(sizes, times, marker='o', color='b', linewidth=2, markersize=8)
axes[0].set_title('Time vs N (Linear)')
axes[0].set_xlabel('N')
axes[0].set_ylabel('Time (sec)')
axes[0].grid(True, linestyle='--', alpha=0.7)

axes[1].loglog(sizes, times, marker='o', color='g', linewidth=2, markersize=8)
axes[1].set_title('Time vs N (Log-Log)')
axes[1].set_xlabel('N (log)')
axes[1].set_ylabel('Time (log)')
axes[1].grid(True, which='both', linestyle='--', alpha=0.7)

axes[2].plot(sizes, gflops, marker='o', color='r', linewidth=2, markersize=8)
axes[2].set_title('Performance (GFLOPS) vs N')
axes[2].set_xlabel('N')
axes[2].set_ylabel('GFLOPS')
axes[2].grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig(OUTPUT_FILE, dpi=150)
print(f"SUCCESS: Graph saved to {OUTPUT_FILE} - plot.py:36")