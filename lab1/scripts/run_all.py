import os
import subprocess
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LAB1_DIR = os.path.dirname(SCRIPT_DIR)

MAIN_EXE = os.path.join(LAB1_DIR, 'main.exe')

sizes = [200, 400, 800, 1200, 1600, 2000]
results = []

for N in sizes:
    print(f"Run for N={N}... - run_all.py:14")
    output = subprocess.check_output([MAIN_EXE, str(N)], shell=True).decode('cp866', errors='ignore')
    match = re.search(r":\s*([\d.]+)", output)
    if match:
        t = float(match.group(1))
        results.append((N, t))
        print(f"> Time: {t} sec. - run_all.py:20")

print("\n TABLE FOR README - run_all.py:22")
print("| Size (N) | Time (sec) | - run_all.py:23")
print("| :: | :: | - run_all.py:24")
for N, t in results:
    print(f"| {N} | {t} | - run_all.py:26")