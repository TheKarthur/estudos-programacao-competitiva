import sys

# ==============================================================================
# TEMPLATE PADRÃO PARA MARATONA DE PROGRAMAÇÃO COMPETITIVA (PYTHON 3)
# ==============================================================================

# 1. AUMENTAR LIMITE DE RECURSÃO (Útil para DFS em árvores/grafos profundos)
sys.setrecursionlimit(3 * 10**5)

# 2. DECORATOR @bootstrap PARA SIMULAR PILHA MANUAL EM RECURSÃO SE AINDA HOUVER RECURSION ERROR
# Uso: adicione @bootstrap acima da função recursiva e use `yield` ao invés de chamar a função diretamente.
# Exemplo:
# @bootstrap
# def dfs(u, p):
#     for v in adj[u]:
#         if v != p:
#             yield dfs(v, u)
#     yield None
from types import GeneratorType
def bootstrap(f, stack=[]):
    def wrappedfunc(*args, **kwargs):
        if stack:
            return f(*args, **kwargs)
        else:
            to = f(*args, **kwargs)
            while True:
                if type(to) is GeneratorType:
                    stack.append(to)
                    to = next(to)
                else:
                    stack.pop()
                    if not stack:
                        return to
                    to = stack[-1].send(to)
    return wrappedfunc

# 3. LEITURA RÁPIDA DE TODA A ENTRADA DE UMA VEZ (O(N) total)
def input_all():
    return sys.stdin.read().split()

def solve():
    # Escreva a solução de um caso de teste aqui
    pass

def main():
    # Leitura otimizada de linha por linha ou por tokens
    input = sys.stdin.readline
    
    # Se houver múltiplos casos de teste (T cases):
    # try:
    #     t_str = input()
    #     if t_str:
    #         t = int(t_str)
    #         for _ in range(t):
    #             solve()
    # except Exception:
    #     pass

    # Se for apenas um caso de teste:
    solve()

if __name__ == '__main__':
    main()
