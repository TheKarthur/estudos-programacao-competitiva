"""
MÓDULO DE PARADIGMAS 01: DOIS PONTEIROS E JANELA DESLIZANTE

As técnicas de Dois Ponteiros (Two Pointers) e Janela Deslizante (Sliding Window)
permitem reduzir a complexidade de algoritmos de sub-arrays / pares de O(N^2) para O(N).
"""

def pair_with_target_sum(arr, target):
    """
    Dois Ponteiros: Encontrar se existe um par (arr[left], arr[right]) em um vetor ORDENADO
    cuja soma é exatamente igual a `target`.
    Complexidade: O(N) tempo, O(1) espaço.
    """
    left, right = 0, len(arr) - 1
    
    while left < right:
        soma_atual = arr[left] + arr[right]
        if soma_atual == target:
            return (left, right)
        elif soma_atual < target:
            left += 1  # Precisamos de um valor maior
        else:
            right -= 1 # Precisamos de um valor menor
            
    return None

def min_subarray_len_with_sum(target_sum, arr):
    """
    Janela Deslizante com Tamanho Variável: Encontrar o menor comprimento de um
    subarray contínuo cuja soma seja >= `target_sum`.
    Complexidade: O(N) tempo (cada ponteiro anda no máximo N passos).
    """
    left = 0
    soma_janela = 0
    menor_comprimento = float('inf')
    
    for right in range(len(arr)):
        soma_janela += arr[right]
        
        # Encolher a janela enquanto a condição for satisfeita
        while soma_janela >= target_sum:
            menor_comprimento = min(menor_comprimento, right - left + 1)
            soma_janela -= arr[left]
            left += 1
            
    return menor_comprimento if menor_comprimento != float('inf') else 0

def demonstracao_dois_ponteiros():
    # 1. Teste de Dois Ponteiros
    vetor_ordenado = [1, 2, 4, 7, 11, 15]
    alvo = 15
    par = pair_with_target_sum(vetor_ordenado, alvo)
    print(f"Par no vetor {vetor_ordenado} com soma {alvo}: índices {par} (valores: {vetor_ordenado[par[0]]} + {vetor_ordenado[par[1]]})")
    assert par == (2, 4) # 4 + 11 = 15

    # 2. Teste de Janela Deslizante
    arr = [2, 3, 1, 2, 4, 3]
    soma_desejada = 7
    menor_len = min_subarray_len_with_sum(soma_desejada, arr)
    print(f"Menor comprimento de sub-array em {arr} com soma >= {soma_desejada}: {menor_len}")
    assert menor_len == 2 # Subarray [4, 3] tem soma 7

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 01: DOIS PONTEIROS E JANELA DESLIZANTE ===")
    demonstracao_dois_ponteiros()
    print("=== MÓDULO 01 EXECUTADO COM SUCESSO ===")
