"""
MÓDULO DE ESTRUTURA DE DADOS 04: DISJOINT SET UNION (DSU / UNION-FIND)

O DSU é uma das estruturas mais utilizadas em maratonas para:
1. Agrupar elementos em conjuntos disjuntos em tempo quase constante (O(α(N)) ≈ O(1)).
2. Detectar ciclos em grafos não-direcionados.
3. Algoritmo de Kruskal (Árvore Geradora Mínima - MST).
"""

class DSU:
    def __init__(self, n):
        # parent[i] aponta para o pai de i. Inicialmente, cada nó é pai de si mesmo.
        self.parent = list(range(n))
        # size[i] armazena o tamanho do componente cuja raiz é i.
        self.size = [1] * n
        self.num_components = n

    def find(self, i):
        """Busca o representante da família de i com Compressão de Caminho (Path Compression)."""
        if self.parent[i] == i:
            return i
        # Compressão de caminho: aponta diretamente para a raiz principal
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        """Unifica os conjuntos de i e j por Tamanho (Union by Size). Retorna True se se uniram agora."""
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i != root_j:
            # Anexa a árvore menor sob a raiz da árvore maior
            if self.size[root_i] < self.size[root_j]:
                root_i, root_j = root_j, root_i
            
            self.parent[root_j] = root_i
            self.size[root_i] += self.size[root_j]
            self.num_components -= 1
            return True
        return False

    def same(self, i, j):
        """Verifica se i e j pertencem ao mesmo componente."""
        return self.find(i) == self.find(j)

    def get_size(self, i):
        """Retorna o tamanho do componente contendo i."""
        return self.size[self.find(i)]


def demonstracao_dsu():
    n = 6 # Elementos 0, 1, 2, 3, 4, 5
    dsu = DSU(n)
    
    dsu.union(0, 1)
    dsu.union(1, 2)
    dsu.union(3, 4)

    print(f"0 e 2 estão no mesmo componente? {dsu.same(0, 2)}")
    assert dsu.same(0, 2) == True

    print(f"0 e 3 estão no mesmo componente? {dsu.same(0, 3)}")
    assert dsu.same(0, 3) == False

    print(f"Tamanho do componente de 0: {dsu.get_size(0)}")
    assert dsu.get_size(0) == 3

    print(f"Número total de componentes: {dsu.num_components}")
    assert dsu.num_components == 3

    # Unindo o grupo {0, 1, 2} com o grupo {3, 4}
    dsu.union(2, 3)
    print(f"Após unir 2 e 3 -> 0 e 4 estão no mesmo componente? {dsu.same(0, 4)}")
    assert dsu.same(0, 4) == True
    assert dsu.num_components == 2

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 04: DSU (UNION-FIND) ===")
    demonstracao_dsu()
    print("=== MÓDULO 04 EXECUTADO COM SUCESSO ===")
