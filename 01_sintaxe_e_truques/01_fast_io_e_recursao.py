import sys
import io

"""
MÓDULO 01: FAST I/O, FORMATAÇÃO E LIMITE DE RECURSÃO

Em maratonas (Codeforces, Beecrowd, ICPC), Python pode estourar o limite de tempo (TLE - Time Limit Exceeded)
apenas na leitura/escrita de dados se forem usadas funções padrão como `input()` e `print()` em loop.
"""

def demonstracao_fast_io():
    # Exemplo simulando entrada massiva usando sys.stdin.read().split()
    dados_entrada = "10 20 30\n40 50 60\n70 80 90\n"
    
    # Em produção, você usaria:
    # tokens = sys.stdin.read().split()
    tokens = dados_entrada.split()
    
    # Convertendo tokens usando iterador (muito rápido e elegante em CP)
    it = iter(tokens)
    
    a = int(next(it))
    b = int(next(it))
    c = int(next(it))
    
    print(f"[Fast I/O] Primeiros valores lidos: a={a}, b={b}, c={c}")
    
    # Para saída rápida:
    # Ao invés de print() em cada iteração de um loop de 10^5 elementos,
    # acumule em uma lista ou use sys.stdout.write()
    saidas = []
    for x in range(5):
        saidas.append(str(x * 10))
    
    sys.stdout.write("\n".join(saidas) + "\n")

def demonstracao_recursao():
    # Por padrão, o limite de recursão em Python é 1000.
    # Em problemas de grafos (DFS) com N = 2*10^5, ocorrerá RecursionError.
    
    # 1. Aumentando o limite:
    sys.setrecursionlimit(3 * 10**5)
    print(f"[Recursão] Limite de recursão alterado para: {sys.getrecursionlimit()}")

def demonstracao_string_digit_limit():
    # Em versões mais recentes do Python (>=3.11), há um limite para conversão int <-> str
    # Se precisar imprimir um número gigantesco (ex: 10^10000), ajuste:
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(50000)
        print("[Python 3.11+] Limite de dígitos int <-> str aumentado.")

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 01: FAST I/O E RECURSÃO ===")
    demonstracao_fast_io()
    demonstracao_recursao()
    demonstracao_string_digit_limit()
    print("=== MÓDULO 01 EXECUTADO COM SUCESSO ===")
