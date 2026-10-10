import os
import subprocess
import re
import csv

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LAB2_DIR = os.path.dirname(SCRIPT_DIR) 
MAIN_EXE = os.path.join(LAB2_DIR, 'main.exe')
RESULTS_CSV = os.path.join(LAB2_DIR, 'results.csv')

SIZES = [200, 400, 800, 1200, 1600, 2000]
THREADS = [1, 2, 4, 6, 8, 12]

results = []

for N in SIZES:
    for T in THREADS:
        print(f"Running N={N}, threads={T}... - run_experiments.py:18")
        try:
            output = subprocess.check_output(
                [MAIN_EXE, str(N), str(T)],
                cwd=LAB2_DIR,
                shell=True
            ).decode('cp866', errors='ignore')
            
            match = re.search(r"Time:\s*([\d.]+)", output)
            if match:
                t = float(match.group(1))
                results.append((N, T, t))
                print(f"> Time: {t:.6f} sec. - run_experiments.py:30")
            else:
                print(f"> ERROR: time not found - run_experiments.py:32")
        except Exception as e:
            print(f"> EXCEPTION: {e} - run_experiments.py:34")

# Сохраняем в CSV
with open(RESULTS_CSV, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['N', 'Threads', 'Time_sec'])
    for N, T, t in results:
        writer.writerow([N, T, f'{t:.6f}'])

print(f"\nDone! Results saved to {RESULTS_CSV} - run_experiments.py:43")
print(f"Total experiments: {len(results)} - run_experiments.py:44")