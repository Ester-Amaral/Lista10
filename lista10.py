import random
import time
import statistics
import pandas as pd

def insertion_sort(arr):
    moves = 0
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            moves += 1
            j -= 1
        a[j + 1] = key
        moves += 1
    return a, moves

def merge_sort(arr):
    moves = 0
    def rec(v):
        nonlocal moves
        if len(v) <= 1:
            return v
        m = len(v)//2
        l = rec(v[:m])
        r = rec(v[m:])
        out = []
        i = j = 0
        while i < len(l) and j < len(r):
            if l[i] <= r[j]:
                out.append(l[i]); i += 1
            else:
                out.append(r[j]); j += 1
            moves += 1
        out.extend(l[i:])
        out.extend(r[j:])
        moves += len(l[i:]) + len(r[j:])
        return out
    return rec(arr[:]), moves

def quick_sort(arr):
    moves = 0
    a = arr[:]

    def qs(lo, hi):
        nonlocal moves
        if lo >= hi:
            return
        pivot = a[(lo + hi)//2]
        i, j = lo, hi
        while i <= j:
            while a[i] < pivot:
                i += 1
            while a[j] > pivot:
                j -= 1
            if i <= j:
                a[i], a[j] = a[j], a[i]
                moves += 1
                i += 1
                j -= 1
        qs(lo, j)
        qs(i, hi)

    qs(0, len(a)-1)
    return a, moves

algorithms = {
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort
}

sizes = [1000, 10000, 100000]
rows = []

for size in sizes:
    base = [random.randint(0, 1_000_000) for _ in range(size)]

    for name, alg in algorithms.items():
        times = []
        moves = None
        interrupted = False

        for _ in range(3):
            start = time.perf_counter()
            _, moves = alg(base.copy())
            elapsed = time.perf_counter() - start

            if elapsed > 300:
                interrupted = True
                break

            times.append(elapsed)

        if interrupted:
            rows.append([name, size, "Interrompido", "-", "-", "-", "-", "-"])
        else:
            rows.append([
                name, size,
                times[0], times[1], times[2],
                statistics.mean(times),
                statistics.stdev(times) if len(times) > 1 else 0,
                moves
            ])

df = pd.DataFrame(rows, columns=[
    "Algoritmo","Tamanho","Exec1(s)","Exec2(s)","Exec3(s)",
    "Média(s)","Desvio","Trocas/Movimentações"
])


display(df)

#Gráfico comparativo
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df_numeric = df.copy()
df_numeric['Média(s)'] = pd.to_numeric(df_numeric['Média(s)'], errors='coerce')
df_numeric = df_numeric.dropna(subset=['Média(s)'])

plt.figure(figsize=(10, 6))
sns.lineplot(data=df_numeric, x='Tamanho', y='Média(s)', hue='Algoritmo', marker='o')
plt.xscale('log')
plt.yscale('log')
plt.title('Comparação do Tempo Médio de Execução por Tamanho do Vetor (Escala Logarítmica)')
plt.xlabel('Tamanho do Vetor')
plt.ylabel('Tempo Médio de Execução (s)')
plt.grid(True, which='both', ls='--', c='0.7')
plt.legend(title='Algoritmo')
plt.tight_layout()
plt.savefig('comparacao_algoritmos_ordenacao.png')
plt.show()
