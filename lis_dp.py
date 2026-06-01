"""
============================================================
  Subsequência Crescente Máxima (LIS)
  Versão: Programação Dinâmica (DP)
============================================================

Complexidade:
  - Tempo : O(n²)  — dois loops aninhados sobre n elementos
  - Espaço: O(n)   — array dp[] de tamanho n
"""

def lis_dp(arr):
    """
    Encontra o comprimento da Longest Increasing Subsequence (LIS)
    usando Programação Dinâmica bottom-up.

    Parâmetros:
        arr (list[int]): sequência de entrada

    Retorna:
        (int, list[int]): comprimento da LIS e a própria subsequência
    """
    n = len(arr)
    if n == 0:
        return 0, []

    # dp[i] = comprimento da LIS terminando no índice i
    dp = [1] * n
    # parent[i] = índice do elemento anterior na LIS ótima terminando em i
    parent = [-1] * n

    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                parent[i] = j

    # Encontra o índice onde a LIS termina
    best_len = max(dp)
    best_idx = dp.index(best_len)

    # Reconstrói a subsequência percorrendo os pais
    subsequence = []
    idx = best_idx
    while idx != -1:
        subsequence.append(arr[idx])
        idx = parent[idx]
    subsequence.reverse()

    return best_len, subsequence


# ── Teste rápido ──────────────────────────────────────────
if __name__ == "__main__":
    exemplos = [
        [10, 9, 2, 5, 3, 7, 101, 18],
        [0, 1, 0, 3, 2, 3],
        [7, 7, 7, 7, 7],
        [1, 3, 6, 7, 9, 4, 10, 5, 6],
    ]

    for seq in exemplos:
        length, subseq = lis_dp(seq)
        print(f"Entrada : {seq}")
        print(f"LIS     : {subseq}  (comprimento = {length})")
        print("-" * 50)
