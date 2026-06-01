"""
============================================================
  Benchmark: LIS — Programação Dinâmica vs Recursão
============================================================

Cenários de teste
-----------------
  Cenário 1 (Melhor caso):   sequência já ordenada crescente → LIS = n
  Cenário 2 (Pior caso):     sequência em ordem decrescente  → LIS = 1

Para cada cenário são testados tamanhos: 50, 100, 200, 400, 600, 800, 1000
"""

import time
import tracemalloc
import random
import statistics
import sys
import os

import matplotlib
matplotlib.use("Agg")          # backend sem janela gráfica
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np

from lis_dp        import lis_dp
from lis_recursive import lis_recursive

# ── Configurações ─────────────────────────────────────────
TAMANHOS   = [50, 100, 200, 400, 600, 800, 1000]
N_REPETICOES = 3          # média de N execuções por ponto
SEED       = 42
random.seed(SEED)

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# ── Geração dos cenários ───────────────────────────────────

def gerar_cenario1(n):
    """Melhor caso: sequência crescente (sem repetições)."""
    return list(range(1, n + 1))


def gerar_cenario2(n):
    """Pior caso: sequência decrescente."""
    return list(range(n, 0, -1))


# ── Medição ───────────────────────────────────────────────

def medir(func, arr):
    """
    Executa func(arr) e retorna (tempo_seg, memoria_pico_kb).
    Usa tracemalloc para memória e time.perf_counter para tempo.
    """
    tracemalloc.start()
    t0 = time.perf_counter()
    resultado = func(arr)
    t1 = time.perf_counter()
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return (t1 - t0), pico / 1024, resultado   # s, KB, resultado


def benchmark(func, gerador, tamanhos, n_rep):
    """
    Retorna listas paralelas de tempo médio (ms) e memória pico (KB)
    para cada tamanho de entrada.
    """
    tempos, memorias = [], []
    for n in tamanhos:
        ts_arr, mem_arr = [], []
        for _ in range(n_rep):
            arr = gerador(n)
            t, mem, _ = medir(func, arr)
            ts_arr.append(t * 1000)   # converte para ms
            mem_arr.append(mem)
        tempos.append(statistics.mean(ts_arr))
        memorias.append(statistics.mean(mem_arr))
    return tempos, memorias


# ── Execução dos benchmarks ────────────────────────────────

print("=" * 60)
print("  BENCHMARK: LIS — DP vs Recursão")
print("=" * 60)

resultados = {}   # {(cenario, metodo): (tempos, memorias)}

for idx_c, (nome_c, gerador) in enumerate([
        ("Cenário 1 — Melhor caso (crescente)", gerar_cenario1),
        ("Cenário 2 — Pior caso (decrescente)", gerar_cenario2)
], start=1):

    print(f"\n▶ {nome_c}")
    for nome_m, func in [("DP", lis_dp), ("Recursiva", lis_recursive)]:
        sys.stdout.write(f"  Executando {nome_m}... ")
        sys.stdout.flush()
        t_list, m_list = benchmark(func, gerador, TAMANHOS, N_REPETICOES)
        resultados[(idx_c, nome_m)] = (t_list, m_list)
        print("OK")

# ── Tabelas ───────────────────────────────────────────────

def imprimir_tabela(cenario_idx, nome_cenario):
    dp_t,  dp_m  = resultados[(cenario_idx, "DP")]
    rec_t, rec_m = resultados[(cenario_idx, "Recursiva")]

    header = f"\n{'─'*72}\n  {nome_cenario}\n{'─'*72}"
    print(header)
    print(f"{'n':>6}  {'DP Tempo(ms)':>14}  {'Rec Tempo(ms)':>14}  "
          f"{'DP Mem(KB)':>12}  {'Rec Mem(KB)':>12}")
    print("─" * 72)
    for i, n in enumerate(TAMANHOS):
        print(f"{n:>6}  {dp_t[i]:>14.4f}  {rec_t[i]:>14.4f}  "
              f"{dp_m[i]:>12.2f}  {rec_m[i]:>12.2f}")
    print("─" * 72)

imprimir_tabela(1, "Cenário 1 — Melhor caso (sequência crescente)")
imprimir_tabela(2, "Cenário 2 — Pior caso   (sequência decrescente)")

# ── Gráficos ──────────────────────────────────────────────

PALETA = {
    "DP"       : "#4F86F7",   # azul
    "Recursiva": "#FF6B6B",   # vermelho-coral
}

CENARIOS = {
    1: "Cenário 1 — Melhor caso (crescente)",
    2: "Cenário 2 — Pior caso (decrescente)",
}


def salvar_grafico(fig, nome):
    caminho = os.path.join(OUTPUT_DIR, nome)
    fig.savefig(caminho, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Gráfico salvo: {nome}")


# ── Figura 1: Tempo × Tamanho (2 cenários, lado a lado) ────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Tempo de Execução × Tamanho da Entrada", fontsize=15, fontweight="bold")

for ax, c_idx in zip(axes, [1, 2]):
    for metodo, cor in PALETA.items():
        t_list, _ = resultados[(c_idx, metodo)]
        ax.plot(TAMANHOS, t_list, marker="o", label=metodo, color=cor, linewidth=2)
    ax.set_title(CENARIOS[c_idx], fontsize=11)
    ax.set_xlabel("Tamanho da entrada (n)")
    ax.set_ylabel("Tempo médio (ms)")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))

plt.tight_layout()
salvar_grafico(fig, "grafico_tempo.png")

# ── Figura 2: Memória × Tamanho (2 cenários, lado a lado) ──
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Memória Consumida × Tamanho da Entrada", fontsize=15, fontweight="bold")

for ax, c_idx in zip(axes, [1, 2]):
    for metodo, cor in PALETA.items():
        _, m_list = resultados[(c_idx, metodo)]
        ax.plot(TAMANHOS, m_list, marker="s", label=metodo, color=cor, linewidth=2)
    ax.set_title(CENARIOS[c_idx], fontsize=11)
    ax.set_xlabel("Tamanho da entrada (n)")
    ax.set_ylabel("Memória pico (KB)")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
salvar_grafico(fig, "grafico_memoria.png")

# ── Figura 3: Barras — comparação lado a lado no maior n ───
n_max = TAMANHOS[-1]
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle(f"Comparação para n = {n_max}", fontsize=15, fontweight="bold")

categorias = list(CENARIOS.values())
x = np.arange(len(categorias))
width = 0.35

# Tempo
t_dp  = [resultados[(c, "DP")][0][-1]        for c in [1, 2]]
t_rec = [resultados[(c, "Recursiva")][0][-1]  for c in [1, 2]]
axes[0].bar(x - width/2, t_dp,  width, label="DP",        color=PALETA["DP"])
axes[0].bar(x + width/2, t_rec, width, label="Recursiva", color=PALETA["Recursiva"])
axes[0].set_title("Tempo (ms)")
axes[0].set_xticks(x)
axes[0].set_xticklabels(["Melhor caso", "Pior caso"])
axes[0].set_ylabel("ms")
axes[0].legend()
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

# Memória
m_dp  = [resultados[(c, "DP")][1][-1]        for c in [1, 2]]
m_rec = [resultados[(c, "Recursiva")][1][-1]  for c in [1, 2]]
axes[1].bar(x - width/2, m_dp,  width, label="DP",        color=PALETA["DP"])
axes[1].bar(x + width/2, m_rec, width, label="Recursiva", color=PALETA["Recursiva"])
axes[1].set_title("Memória pico (KB)")
axes[1].set_xticks(x)
axes[1].set_xticklabels(["Melhor caso", "Pior caso"])
axes[1].set_ylabel("KB")
axes[1].legend()
axes[1].grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
salvar_grafico(fig, "grafico_comparativo_barras.png")

# ── Figura 4: Curva teórica O(n²) sobreposta ───────────────
fig, ax = plt.subplots(figsize=(9, 5))
ns = np.array(TAMANHOS, dtype=float)

for c_idx, estilo in [(1, "-"), (2, "--")]:
    for metodo, cor in PALETA.items():
        t_list, _ = resultados[(c_idx, metodo)]
        label = f"{metodo} — C{c_idx}"
        ax.plot(ns, t_list, marker="o", label=label, color=cor,
                linestyle=estilo, linewidth=1.8)

# Curva de referência O(n²) escalonada para o DP-cenário-1
t_dp_c1 = resultados[(1, "DP")][0]
scale = t_dp_c1[-1] / (ns[-1] ** 2)
ax.plot(ns, scale * ns**2, "k:", linewidth=1.5, label="O(n²) teórico")

ax.set_title("Tempo × n com curva O(n²) de referência", fontsize=13, fontweight="bold")
ax.set_xlabel("Tamanho da entrada (n)")
ax.set_ylabel("Tempo médio (ms)")
ax.legend(fontsize=8, ncol=2)
ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
salvar_grafico(fig, "grafico_curva_teorica.png")

print("\n✔  Benchmark concluído. Todos os gráficos foram salvos.")
