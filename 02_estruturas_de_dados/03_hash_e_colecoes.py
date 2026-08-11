from collections import defaultdict, Counter
import random

"""
MÓDULO DE ESTRUTURA DE DADOS 03: TABELAS HASH E COLEÇÕES (defaultdict, Counter)

O módulo `collections` traz coleções baseadas em tabelas hash otimizadas em C.
Também cobrimos o truque anti-hash-collision indispensável para plataformas como Codeforces.
"""

def demonstracao_defaultdict():
    # 1. Agrupando grafos / listas sem checar `if u not in adj`
    adj = defaultdict(list)
    arestas = [(1, 2), (1, 3), (2, 3)]
    for u, v in arestas:
        adj[u].append(v)
        adj[v].append(u)
        
    print(f"Lista de adjacência (defaultdict): {dict(adj)}")
    assert adj[1] == [2, 3]
    
    # 2. Contagem padrão sem KeyError
    freq = defaultdict(int)
    palavras = ["gato", "cão", "gato", "pássaro"]
    for p in palavras:
        freq[p] += 1
        
    print(f"Frequências com defaultdict(int): {dict(freq)}")
    assert freq["gato"] == 2 and freq["peixe"] == 0

def demonstracao_counter():
    arr = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    c = Counter(arr)
    
    print(f"Counter de frequências: {c}")
    assert c[3] == 3 and c[4] == 4
    
    # Elementos mais comuns em O(N log K)
    top2 = c.most_common(2) # [(4, 4), (3, 3)]
    print(f"Top 2 mais comuns: {top2}")
    assert top2[0] == (4, 4)

def demonstracao_anti_hash_collision():
    """
    TRUQUE ANTI-HASH-COLLISION (Fundamentar para Codeforces em Python/PyPy):
    Casos de teste hackeados usam inteiros específicos cujos hashes colidem (ex: múltiplos do módulo do hash).
    Solução: Aplique XOR com um número aleatório (RANDOM_KEY) gerado uma vez no início da execução!
    """
    RANDOM_KEY = random.randint(1, 10**9)
    
    def safe_hash(x):
        return x ^ RANDOM_KEY

    # Usando em um dicionário ou conjunto seguro:
    safe_dict = {}
    valores = [10, 20, 30]
    
    for v in valores:
        safe_dict[safe_hash(v)] = f"Valor_{v}"
        
    # Leitura segura:
    resultado = safe_dict.get(safe_hash(20))
    print(f"[Anti-Hash] Chave segura lida com sucesso: {resultado}")
    assert resultado == "Valor_20"

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 03: TABELAS HASH E COLEÇÕES ===")
    demonstracao_defaultdict()
    demonstracao_counter()
    demonstracao_anti_hash_collision()
    print("=== MÓDULO 03 EXECUTADO COM SUCESSO ===")
