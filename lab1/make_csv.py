import csv

sizes = [200, 400, 800, 1200, 1600, 2000]
times = [0.0820618, 0.660717, 5.25674, 20.6537, 56.0251, 124.097]
max_diffs = [5.0e-7, 5.0e-7, 5.0e-7, 5.0e-7, 5.0e-7, 5.0e-7]

rows = []
for i, N in enumerate(sizes):
    t = times[i]
    gflops = (2 * N**3) / (t * 1e9)
    if i > 0 and N == 2 * sizes[i-1]:
        ratio = t / times[i-1]
        ratio_str = f'{ratio:.2f}'
    else:
        ratio_str = '—'
    rows.append([N, f'{t:.6f}', f'{gflops:.4f}', f'{max_diffs[i]:.2e}', ratio_str])

with open('results.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['N', 'Time_sec', 'GFLOPS', 'Max_diff', 'T(2N)/T(N)'])
    for row in rows:
        writer.writerow(row)

print("results.csv created - make_csv.py:24")