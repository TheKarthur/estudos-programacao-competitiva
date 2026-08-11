"""
MÓDULO DE PARADIGMAS 02: SOMA PREFIXA (1D/2D) E ARRAY DIFERENÇA

1. Soma Prefixa: Permite responder "Qual a soma no intervalo [L..R]?" em O(1) após pré-processamento O(N).
2. Array Diferença: Permite fazer N atualizações de intervalo "Adicione V de L até R" em O(1) por atualização!
"""

class PrefixSum1D:
    def __init__(self, arr):
        self.pref = [0] * (len(arr) + 1)
        for i in range(len(arr)):
            self.pref[i + 1] = self.pref[i] + arr[i]

    def query(self, left, right):
        """Retorna a soma de arr[left..right] inclusivo em O(1)."""
        return self.pref[right + 1] - self.pref[left]

class PrefixSum2D:
    """Soma de Submatriz 2D em O(1)."""
    def __init__(self, matrix):
        R = len(matrix)
        C = len(matrix[0]) if R > 0 else 0
        self.pref = [[0] * (C + 1) for _ in range(R + 1)]
        
        for r in range(R):
            for c in range(C):
                self.pref[r + 1][c + 1] = (matrix[r][c] +
                                           self.pref[r][c + 1] +
                                           self.pref[r + 1][c] -
                                           self.pref[r][c])

    def query(self, r1, c1, r2, c2):
        """Soma do retângulo superior-esquerdo (r1, c1) até inferior-direito (r2, c2) inclusivos."""
        return (self.pref[r2 + 1][c2 + 1] -
                self.pref[r1][c2 + 1] -
                self.pref[r2 + 1][c1] +
                self.pref[r1][c1])

class DifferenceArray:
    """Array Diferença para Atualizações de Intervalo em O(1)."""
    def __init__(self, n):
        self.n = n
        self.diff = [0] * (n + 2)

    def add_range(self, l, r, val):
        """Soma `val` em todas as posições de l até r (inclusive) em O(1)."""
        self.diff[l] += val
        self.diff[r + 1] -= val

    def get_final_array(self):
        """Reconstrói o vetor final aplicando a soma acumulada em O(N)."""
        res = [0] * self.n
        curr = 0
        for i in range(self.n):
            curr += self.diff[i]
            res[i] = curr
        return res


def demonstracao_soma_prefixa_e_diferenca():
    # 1. Soma Prefixa 1D
    arr = [2, 4, 1, 5, 8]
    pref1d = PrefixSum1D(arr)
    # Soma de arr[1..3] -> (4 + 1 + 5) = 10
    print(f"Soma Prefixa 1D em arr[1..3]: {pref1d.query(1, 3)}")
    assert pref1d.query(1, 3) == 10

    # 2. Soma Prefixa 2D
    matriz = [
        [3, 0, 1, 4, 2],
        [5, 6, 3, 2, 1],
        [1, 2, 0, 1, 5],
        [4, 1, 0, 1, 7],
        [1, 0, 3, 0, 5]
    ]
    pref2d = PrefixSum2D(matriz)
    # Soma do retângulo (2, 1) até (4, 3) -> 8
    soma_submatriz = pref2d.query(2, 1, 4, 3)
    print(f"Soma da submatriz (2,1) até (4,3): {soma_submatriz}")
    assert soma_submatriz == 8

    # 3. Array Diferença
    diff = DifferenceArray(5)
    diff.add_range(1, 3, 10)  # Adiciona 10 em [1..3]
    diff.add_range(2, 4, 5)   # Adiciona 5 em [2..4]
    
    # Resultado esperado:
    # idx 0: 0
    # idx 1: 10
    # idx 2: 10 + 5 = 15
    # idx 3: 10 + 5 = 15
    # idx 4: 5
    res = diff.get_final_array()
    print(f"Array final reconstruído após atualizações de intervalo em O(1): {res}")
    assert res == [0, 10, 15, 15, 5]

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 02: SOMA PREFIXA E ARRAY DIFERENÇA ===")
    demonstracao_soma_prefixa_e_diferenca()
    print("=== MÓDULO 02 EXECUTADO COM SUCESSO ===")
