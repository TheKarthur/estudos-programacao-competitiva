from collections import deque

"""
MÓDULO DE ESTRUTURAS DE DADOS 01: DEQUES E FILAS (collections.deque)

Listas comuns em Python (`list`) possuem inserção/remoção no final em O(1),
mas remoção ou inserção no início (`list.pop(0)` ou `list.insert(0, val)`) custa O(N)!
O `collections.deque` (Double-ended Queue) é uma fila de duas pontas que suporta
remoção e inserção em AMBAS as extremidades em O(1).
"""

def demonstracao_deque_basico():
    dq = deque()
    
    # Inserção
    dq.append(10)        # Adiciona à direita: [10]
    dq.append(20)        # Adiciona à direita: [10, 20]
    dq.appendleft(5)     # Adiciona à esquerda: [5, 10, 20]
    
    print(f"Deque após inserções: {dq}")
    assert list(dq) == [5, 10, 20]
    
    # Remoção em O(1)
    esq = dq.popleft()   # Remove da esquerda: 5
    dir_val = dq.pop()   # Remove da direita: 20
    
    print(f"Removido esquerda: {esq}, Removido direita: {dir_val}, Restou: {dq}")
    assert esq == 5 and dir_val == 20 and dq[0] == 10

def sliding_window_maximum(nums, k):
    """
    Problema Clássico: Máximo em cada Janela Deslizante de tamanho K.
    Complexidade: O(N) no total (cada elemento entra e sai do deque 1 única vez).
    """
    dq = deque() # Armazena ÍNDICES de forma estritamente decrescente pelos valores
    resultado = []
    
    for i in range(len(nums)):
        # 1. Remover índices fora da janela atual [i - k + 1, i]
        if dq and dq[0] <= i - k:
            dq.popleft()
            
        # 2. Manter deque decrescente: remover elementos menores que nums[i] do final
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
            
        # 3. Adicionar índice atual
        dq.append(i)
        
        # 4. O elemento da frente (dq[0]) é sempre o maior elemento da janela atual
        if i >= k - 1:
            resultado.append(nums[dq[0]])
            
    return resultado

def demonstracao_sliding_window():
    arr = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    maximos = sliding_window_maximum(arr, k)
    print(f"Array: {arr}, K={k}")
    print(f"Máximo em cada janela deslizante de tamanho {k}: {maximos}")
    assert maximos == [3, 3, 5, 5, 6, 7]

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 01: DEQUES E FILAS ===")
    demonstracao_deque_basico()
    demonstracao_sliding_window()
    print("=== MÓDULO 01 EXECUTADO COM SUCESSO ===")
