import itertools
import functools

"""
MÓDULO 02: ITERTOOLS E FUNCTOOLS

As bibliotecas `itertools` e `functools` fornecem ferramentas prontas implementadas em C
extremamente rápidas para problemas combinatórios, somas acumuladas e memoização (DP).
"""

def demonstracao_itertools():
    elementos = [1, 2, 3]
    
    # 1. Permutações: N! arranjos
    perms = list(itertools.permutations(elementos))
    print(f"Permutações de {elementos}: {perms}")
    assert len(perms) == 6
    
    # 2. Combinações: C(n, k)
    combs = list(itertools.combinations(elementos, 2))
    print(f"Combinações 2 a 2 de {elementos}: {combs}")
    assert len(combs) == 3
    
    # 3. Produto cartesiano (útil para loops aninhados / brute force com K posições)
    prod = list(itertools.product([0, 1], repeat=3)) # 2^3 possibilidades
    print(f"Produto cartesiano (0/1 em 3 posições): {prod}")
    assert len(prod) == 8
    
    # 4. Accumulate (Somas prefixadas rápidas)
    arr = [3, 1, 4, 1, 5]
    pref = list(itertools.accumulate(arr))
    print(f"Array original: {arr} -> Soma prefixada (accumulate): {pref}")
    assert pref == [3, 4, 8, 9, 14]

def demonstracao_functools():
    # 1. Memoização automática (@cache ou @lru_cache)
    # Transforma funções recursivas simples em Programação Dinâmica!
    @functools.cache
    def fib(n):
        if n <= 1:
            return n
        return fib(n - 1) + fib(n - 2)
    
    print(f"Fibonacci(50) usando @cache: {fib(50)}")
    assert fib(50) == 12586269025
    
    # 2. Ordenação Customizada com cmp_to_key
    # Exemplo: Ordenar números formatados como string para formar o maior número possível
    # Ex: ["3", "30", "34", "5", "9"] -> Maior número: "9534330"
    def compara(a, b):
        if a + b > b + a:
            return -1 # 'a' deve vir antes
        elif a + b < b + a:
            return 1  # 'b' deve vir antes
        else:
            return 0

    nums = ["3", "30", "34", "5", "9"]
    nums.sort(key=functools.cmp_to_key(compara))
    resultado = "".join(nums)
    print(f"Maior número concatenado (usando cmp_to_key): {resultado}")
    assert resultado == "9534330"

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 02: ITERTOOLS E FUNCTOOLS ===")
    demonstracao_itertools()
    demonstracao_functools()
    print("=== MÓDULO 02 EXECUTADO COM SUCESSO ===")
