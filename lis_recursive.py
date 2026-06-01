"""
============================================================
  Subsequência Crescente Máxima (LIS)
  Versão: Recursão com Memoização
============================================================

Complexidade:
  - Tempo : O(n²)  — cada subproblema (i, prev) é calculado 1×
  - Espaço: O(n²)  — tabela de memoização memo[n][n+1]
             + O(n) na pilha de recursão

A recursão "pura" sem memo seria O(2ⁿ) no pior caso;
aqui usamos memoização para reduzir a O(n²).
"""

import sys

sys.setrecursionlimit(100_000)   # necessário para entradas grandes


def lis_recursive(arr):
    """
    Encontra o comprimento da LIS usando recursão com memoização top-down.

    Parâmetros:
        arr (list[int]): sequência de entrada

    Retorna:
        (int, list[int]): comprimento da LIS e a própria subsequência
    """
    n = len(arr)
    if n == 0:
        return 0, []

    # memo[(i, prev_idx)] = comprimento máximo da LIS a partir do índice i
    # com o índice do elemento anterior sendo prev_idx  (-1 = nenhum)
    memo = {}

    def _helper(i, prev_idx):
        """Retorna o comprimento da LIS a partir de arr[i], dado prev_idx."""
        if i == n:
            return 0
        if (i, prev_idx) in memo:
            return memo[(i, prev_idx)]

        # Opção 1: não inclui arr[i]
        best = _helper(i + 1, prev_idx)

        # Opção 2: inclui arr[i], se for maior que o elemento anterior
        if prev_idx == -1 or arr[i] > arr[prev_idx]:
            include = 1 + _helper(i + 1, i)
            if include > best:
                best = include

        memo[(i, prev_idx)] = best
        return best

    # ── Reconstrução da subsequência ──────────────────────
    def _reconstruct():
        subseq = []
        prev_idx = -1
        for i in range(n):
            # Verifica se incluir arr[i] leva ao comprimento ótimo
            cond = prev_idx == -1 or arr[i] > arr[prev_idx]
            if cond:
                with_i    = 1 + _helper(i + 1, i)
                without_i = _helper(i + 1, prev_idx)
                if with_i > without_i:
                    # Inclui arr[i] e avança prev_idx
                    subseq.append(arr[i])
                    prev_idx = i
                    continue
            # Não inclui arr[i]
        return subseq

    length = _helper(0, -1)
    subsequence = _reconstruct()
    return length, subsequence


# ── Teste rápido ──────────────────────────────────────────
if __name__ == "__main__":
    exemplos = [
        [10, 9, 2, 5, 3, 7, 101, 18],
        [0, 1, 0, 3, 2, 3],
        [7, 7, 7, 7, 7],
        [1, 3, 6, 7, 9, 4, 10, 5, 6],
    ]

    for seq in exemplos:
        length, subseq = lis_recursive(seq)
        print(f"Entrada : {seq}")
        print(f"LIS     : {subseq}  (comprimento = {length})")
        print("-" * 50)
