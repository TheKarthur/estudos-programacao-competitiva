import bisect
import math

"""
MÓDULO 03: BISECT, MATH E OPERAÇÕES BITWISE

Em programação competitiva, operações matemáticas otimizadas e busca binária nativa
são essenciais. O módulo `bisect` substitui `std::lower_bound` e `std::upper_bound` do C++.
"""

def demonstracao_bisect():
    # O array DEVE estar ordenado!
    arr = [10, 20, 30, 30, 30, 40, 50]
    
    # 1. bisect_left (Equivalente a std::lower_bound no C++)
    # Retorna o primeiro índice onde o elemento X pode ser inserido sem quebrar a ordem.
    # Se X já existe no array, retorna o índice da primeira ocorrência de X.
    idx_left = bisect.bisect_left(arr, 30)
    print(f"Array: {arr}")
    print(f"bisect_left(arr, 30): índice {idx_left} (valor: {arr[idx_left]})")
    assert idx_left == 2
    
    # 2. bisect_right (Equivalente a std::upper_bound no C++)
    # Retorna o índice após a última ocorrência de X.
    idx_right = bisect.bisect_right(arr, 30)
    print(f"bisect_right(arr, 30): índice {idx_right} (valor anterior: {arr[idx_right-1]})")
    assert idx_right == 5
    
    # Quantidade de elementos iguais a 30 em O(log N):
    qtd_30 = idx_right - idx_left
    print(f"Quantidade de elementos iguais a 30 (idx_right - idx_left): {qtd_30}")
    assert qtd_30 == 3

def demonstracao_math():
    # 1. MDC (GCD) e MMC (LCM)
    a, b = 24, 36
    g = math.gcd(a, b)
    l = math.lcm(a, b)
    print(f"MDC({a}, {b}) = {g}, MMC({a}, {b}) = {l}")
    assert g == 12 and l == 72
    
    # 2. Exponenciação Modular rápida: pow(base, exp, mod) em O(log EXP)
    # Evita estouro de memória e calcula (base^exp) % mod instantaneamente
    base, exp, mod = 2, 100, 10**9 + 7
    ans = pow(base, exp, mod)
    print(f"(2^100) % (10^9 + 7) = {ans}")
    assert ans == 976371285
    
    # 3. Raiz Quadrada Inteira exata (evita imprecisão de ponto flutuante em números grandes)
    val = 10**18 + 7
    root = math.isqrt(val)
    print(f"Raiz quadrada inteira de 10^18 + 7: {root}")
    assert root * root <= val < (root + 1) ** 2

def demonstracao_bitwise():
    x = 44 # Em binário: 101100
    
    # 1. Contagem de bits '1' ativos (Python 3.10+)
    count_ones = x.bit_count()
    print(f"Quantidade de bits 1 em {x} (101100): {count_ones}")
    assert count_ones == 3
    
    # 2. Isolar o bit menos significativo (Lowest Set Bit): x & -x (Muito usado em Fenwick Tree)
    lsb = x & -x
    print(f"Bit menos significativo (Lowest Set Bit) de {x}: {lsb} (binário: {bin(lsb)})")
    assert lsb == 4
    
    # 3. Verificar se X é potência de 2: (x > 0) e (x & (x - 1)) == 0
    is_pow2 = (x > 0) and ((x & (x - 1)) == 0)
    print(f"{x} é potência de 2? {is_pow2}")
    assert is_pow2 == False
    assert (32 > 0) and ((32 & (32 - 1)) == 0) == True

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 03: BISECT, MATH E BITWISE ===")
    demonstracao_bisect()
    demonstracao_math()
    demonstracao_bitwise()
    print("=== MÓDULO 03 EXECUTADO COM SUCESSO ===")
