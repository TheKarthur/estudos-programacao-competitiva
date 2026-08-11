import heapq

"""
MÓDULO DE ESTRUTURAS DE DADOS 02: FILAS COM PREFERÊNCIA / PRIORIDADE (heapq)

O módulo `heapq` implementa um Min-Heap sobre uma lista comum de Python.
Operações:
- heappush(heap, item): O(log N)
- heappop(heap): Remove e retorna o MENOR elemento em O(log N)
- heapify(lista): Transforma uma lista qualquer em Min-Heap em O(N)!
"""

def demonstracao_min_heap():
    h = []
    elementos = [5, 1, 8, 3, 2]
    for x in elementos:
        heapq.heappush(h, x)
        
    print(f"Heap estrutura interna (lista): {h}")
    
    ordenado = []
    while h:
        ordenado.append(heapq.heappop(h))
        
    print(f"Elementos extraídos em ordem crescente (Min-Heap): {ordenado}")
    assert ordenado == [1, 2, 3, 5, 8]

def demonstracao_max_heap():
    # Para usar Max-Heap em Python, multiplicamos os valores por -1!
    elementos = [5, 1, 8, 3, 2]
    max_h = []
    
    for x in elementos:
        heapq.heappush(max_h, -x)
        
    maior = -heapq.heappop(max_h)
    print(f"Maior elemento extraído do Max-Heap: {maior}")
    assert maior == 8

class MedianFinder:
    """
    Problema Clássico: Manter a Mediana Dinâmica de um fluxo de números em O(log N) por inserção.
    Usa dois heaps:
    - max_heap (metade inferior dos números, simula max-heap invertendo o sinal)
    - min_heap (metade superior dos números)
    """
    def __init__(self):
        self.small = [] # Max-heap (armazenado negativo)
        self.large = [] # Min-heap
        
    def add_num(self, num):
        # 1. Adicionar no max-heap da metade menor
        heapq.heappush(self.small, -num)
        
        # 2. Garantir que todo elemento de small <= todo elemento de large
        if self.small and self.large and (-self.small[0]) > self.large[0]:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
            
        # 3. Balancear tamanhos (len(small) pode ser no máximo len(large) + 1)
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        elif len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)
            
    def find_median(self):
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0

def demonstracao_mediana_dinamica():
    mf = MedianFinder()
    stream = [5, 15, 1, 3]
    # Inserções e medianas esperadas:
    # 5 -> [5] -> Mediana = 5
    # 15 -> [5, 15] -> Mediana = 10
    # 1 -> [1, 5, 15] -> Mediana = 5
    # 3 -> [1, 3, 5, 15] -> Mediana = (3+5)/2 = 4
    medianas = []
    for num in stream:
        mf.add_num(num)
        medianas.append(mf.find_median())
        
    print(f"Medianas dinâmicas para o fluxo {stream}: {medianas}")
    assert medianas == [5.0, 10.0, 5.0, 4.0]

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 02: HEAPQ E FILAS COM PREFERÊNCIA ===")
    demonstracao_min_heap()
    demonstracao_max_heap()
    demonstracao_mediana_dinamica()
    print("=== MÓDULO 02 EXECUTADO COM SUCESSO ===")
