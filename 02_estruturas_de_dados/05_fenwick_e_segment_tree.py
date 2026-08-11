"""
MÓDULO DE ESTRUTURA DE DADOS 05: FENWICK TREE (BIT) E SEGMENT TREE

A Fenwick Tree (Binary Indexed Tree - BIT) permite:
1. Atualização pontual de um elemento em O(log N).
2. Consulta de soma de intervalo [1..R] ou [L..R] em O(log N).
Tudo isso utilizando apenas um vetor simples de tamanho N+1 e operações bitwise (x & -x)!
"""

class FenwickTree:
    """Indexação de 1 até N."""
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def add(self, idx, val):
        """Soma `val` na posição `idx` em O(log N)."""
        while idx <= self.n:
            self.tree[idx] += val
            idx += idx & -idx  # Soma o menor bit ativo (Lowest Set Bit)

    def query(self, idx):
        """Retorna a soma do prefixo [1..idx] em O(log N)."""
        s = 0
        while idx > 0:
            s += self.tree[idx]
            idx -= idx & -idx  # Subtrai o menor bit ativo
        return s

    def range_query(self, left, right):
        """Retorna a soma no intervalo [left..right] inclusivo em O(log N)."""
        if left > right:
            return 0
        return self.query(right) - self.query(left - 1)


def demonstracao_fenwick():
    arr = [3, 2, -1, 6, 5, 4, -3, 3, 7, 2, 3] # 11 elementos
    n = len(arr)
    
    bit = FenwickTree(n)
    
    # Construção da BIT em O(N log N) chamando add (ou O(N) acumulado)
    for i in range(n):
        bit.add(i + 1, arr[i]) # Converter 0-indexed para 1-indexed

    # Consulta de Soma de Prefixo [1..5] -> (3 + 2 + -1 + 6 + 5) = 15
    soma_pref_5 = bit.query(5)
    print(f"Soma dos primeiros 5 elementos: {soma_pref_5}")
    assert soma_pref_5 == 15

    # Consulta de Soma de Intervalo [3..7] (0-indexed: arr[2..6] -> [-1, 6, 5, 4, -3]) = 11
    soma_range = bit.range_query(3, 7)
    print(f"Soma no intervalo 1-indexed [3..7]: {soma_range}")
    assert soma_range == 11

    # Atualização pontual: Somar 10 na posição 3 (arr[2] passa de -1 para 9)
    bit.add(3, 10)
    nova_soma_range = bit.range_query(3, 7)
    print(f"Soma no intervalo [3..7] após adicionar +10 no idx 3: {nova_soma_range}")
    assert nova_soma_range == 21

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 05: FENWICK TREE (BIT) ===")
    demonstracao_fenwick()
    print("=== MÓDULO 05 EXECUTADO COM SUCESSO ===")
