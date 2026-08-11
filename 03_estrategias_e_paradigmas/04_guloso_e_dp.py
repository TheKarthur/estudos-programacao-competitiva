import bisect

"""
MÓDULO DE PARADIGMAS 04: ALGORITMOS GULOSOS E PROGRAMAÇÃO DINÂMICA (DP)

1. Gulosos (Greedy): Tomar a decisão otimizada local em cada passo esperando obter a solução global ótima.
2. Programação Dinâmica (DP): Quebrar um problema em subproblemas sobrepostos e memorizar os resultados.
"""

def activity_selection(intervals):
    """
    Algoritmo Guloso Clássico: Seleção de Atividades / Intervalos não sobrepostos.
    Regra Gulosa: Sempre escolha a atividade que termina mais cedo!
    Complexidade: O(N log N) devido à ordenação.
    """
    # Ordenar pelo horário de término (fim)
    intervals.sort(key=lambda x: x[1])
    
    count = 0
    last_end = -1
    selecionados = []
    
    for start, end in intervals:
        if start >= last_end:
            count += 1
            last_end = end
            selecionados.append((start, end))
            
    return count, selecionados

def knapsack_01(weights, values, capacity):
    """
    DP Clássica: Problema da Mochila 0/1 (Knapsack 0/1)
    Com otimização de espaço 1D: O(W) de memória e O(N * W) de tempo.
    """
    dp = [0] * (capacity + 1)
    
    for i in range(len(weights)):
        w = weights[i]
        v = values[i]
        # Iterar de trás para frente para garantir que cada item seja usado NO MÁXIMO 1 VEZ
        for cap in range(capacity, w - 1, -1):
            dp[cap] = max(dp[cap], dp[cap - w] + v)
            
    return dp[capacity]

def longest_increasing_subsequence(arr):
    """
    DP com Busca Binária: Subsequência Crescente Máxima (LIS) em O(N log N).
    Mantém um array `tails` onde tails[i] guarda o menor elemento que termina uma LIS de tamanho i+1.
    """
    tails = []
    for x in arr:
        idx = bisect.bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
    return len(tails)


def demonstracao_guloso_e_dp():
    # 1. Teste de Algoritmo Guloso (Atividades)
    atividades = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]
    max_atividades, escolhidas = activity_selection(atividades)
    print(f"Número máximo de atividades não-sobrepostas: {max_atividades}")
    print(f"Atividades escolhidas: {escolhidas}")
    assert max_atividades == 4

    # 2. Teste de DP (Mochila 0/1)
    pesos = [2, 3, 4, 5]
    valores = [3, 4, 5, 6]
    capacidade = 5
    max_valor = knapsack_01(pesos, valores, capacidade)
    print(f"Valor máximo na Mochila (Capacidade={capacidade}): {max_valor}")
    assert max_valor == 7 # Itens de peso 2 e 3 -> valor 3 + 4 = 7

    # 3. Teste de LIS O(N log N)
    vetor = [10, 9, 2, 5, 3, 7, 101, 18]
    lis_len = longest_increasing_subsequence(vetor)
    print(f"Comprimento da LIS em {vetor}: {lis_len}")
    assert lis_len == 4 # [2, 3, 7, 101] ou [2, 5, 7, 101]

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 04: GULOSO E PROGRAMAÇÃO DINÂMICA ===")
    demonstracao_guloso_e_dp()
    print("=== MÓDULO 04 EXECUTADO COM SUCESSO ===")
