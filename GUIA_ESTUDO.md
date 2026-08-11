# Guia Completo de Estudos para Maratona de Programação com Python

Bem-vindo ao seu guia de estudos para Maratonas de Programação Competitiva em Python! Este material foi projetado especificamente para cobrir sintaxe otimizada, estruturas de dados de alto desempenho e estratégias completas de resolução de problemas.

---

## 1. Regra de Ouro de Complexidade de Tempo (O-Notation)

Nas maratonas, o limite padrão de tempo por problema costuma ser de **1 a 2 segundos**.
Em **Python (CPython/PyPy3)**, considere a tabela prática abaixo para planejar o algoritmo correto com base no tamanho da entrada ($N$):

| Valor Máximo de $N$ | Complexidade Limite Esperada | Exemplos de Algoritmos |
| :--- | :--- | :--- |
| $N \le 10$ ou $N \le 12$ | $O(N!)$ ou $O(2^N \cdot N)$ | Força bruta, Backtracking, DP com Máscara de Bits |
| $N \le 20$ | $O(2^N)$ | Busca Exaustiva, Subset Sum |
| $N \le 500$ | $O(N^3)$ | Floyd-Warshall (menor caminho em grafos 2D), DP 3D |
| $N \le 3.000$ | $O(N^2)$ | DP 2D, Loops duplos, Algoritmo de Prim simples |
| $N \le 2 \cdot 10^5$ | $O(N \log N)$ | Ordenação, Busca Binária, Dijkstra, DSU, Fenwick Tree/BIT |
| $N \le 10^6$ | $O(N)$ ou $O(N \log N)$ | Dois Ponteiros, Janela Deslizante, Crivo de Eratóstenes, BFS/DFS |
| $N \le 10^{12}$ | $O(\sqrt{N})$ | Fatoração de Primos, Divisores |
| $N \le 10^{18}$ | $O(\log N)$ ou $O(1)$ | Busca Binária na Resposta, Exponenciação Modular, MDC |

---

## 2. Mapa dos Módulos Práticos de Código

No diretório `/home/arthur/prog-competitiva`, você encontrará exemplos executáveis com explicações detalhadas e testes automatizados:

### 📄 `template.py`
Seu ponto de partida em qualquer competição. Contém:
- Fast I/O integrado (`sys.stdin.read().split()`)
- Aumento de limite de recursão (`sys.setrecursionlimit`)
- Decorator `@bootstrap` para simulação manual de pilha caso o limite de recursão seja excedido.

### 📁 `01_sintaxe_e_truques/`
1. [01_fast_io_e_recursao.py](file:///home/arthur/prog-competitiva/01_sintaxe_e_truques/01_fast_io_e_recursao.py): Leitura veloz de entradas massivas e controle de pilha.
2. [02_itertools_e_functools.py](file:///home/arthur/prog-competitiva/01_sintaxe_e_truques/02_itertools_e_functools.py): Permutações, combinações, produto acumulado e memoização automática (`@cache`).
3. [03_bisect_e_math.py](file:///home/arthur/prog-competitiva/01_sintaxe_e_truques/03_bisect_e_math.py): Busca binária nativa, MDC/MMC, raiz quadrada inteira e truques de *bitwise*.

### 📁 `02_estruturas_de_dados/`
1. [01_deques_e_filas.py](file:///home/arthur/prog-competitiva/02_estruturas_de_dados/01_deques_e_filas.py): Fila de duas pontas (`deque`) e Janela Deslizante Máxima em $O(N)$.
2. [02_heapq_e_filas_prioridade.py](file:///home/arthur/prog-competitiva/02_estruturas_de_dados/02_heapq_e_filas_prioridade.py): Min-Heap, Max-Heap e Mediana Dinâmica (Two Heaps).
3. [03_hash_e_colecoes.py](file:///home/arthur/prog-competitiva/02_estruturas_de_dados/03_hash_e_colecoes.py): `defaultdict`, `Counter` e proteção contra colisões de hash (Anti-Hash Hacking no Codeforces).
4. [04_dsu_union_find.py](file:///home/arthur/prog-competitiva/02_estruturas_de_dados/04_dsu_union_find.py): Disjoint Set Union com compressão de caminho e união por tamanho em $O(\alpha(N))$.
5. [05_fenwick_e_segment_tree.py](file:///home/arthur/prog-competitiva/02_estruturas_de_dados/05_fenwick_e_segment_tree.py): Binary Indexed Tree (BIT) para atualizações e consultas de intervalo em $O(\log N)$.

### 📁 `03_estrategias_e_paradigmas/`
1. [01_dois_ponteiros_e_janela_deslizante.py](file:///home/arthur/prog-competitiva/03_estrategias_e_paradigmas/01_dois_ponteiros_e_janela_deslizante.py): Busca de pares e subarrays contínuos com restrição em $O(N)$.
2. [02_soma_prefixa_e_array_diferenca.py](file:///home/arthur/prog-competitiva/03_estrategias_e_paradigmas/02_soma_prefixa_e_array_diferenca.py): Consultas de submatriz em $O(1)$ e atualizações de intervalo em $O(1)$.
3. [03_busca_binaria_na_resposta.py](file:///home/arthur/prog-competitiva/03_estrategias_e_paradigmas/03_busca_binaria_na_resposta.py): Otimização de parâmetros monotônicos com `check(mid)`.
4. [04_guloso_e_dp.py](file:///home/arthur/prog-competitiva/03_estrategias_e_paradigmas/04_guloso_e_dp.py): Escolha gulosa, Mochila 0/1 com otimização 1D e LIS em $O(N \log N)$.
5. [05_grafos_bfs_dfs_dijkstra.py](file:///home/arthur/prog-competitiva/03_estrategias_e_paradigmas/05_grafos_bfs_dfs_dijkstra.py): Representação por lista de adjacência, BFS, DFS e Dijkstra.

---

## 3. Plataformas Recomendadas e Roteiro Prático

1. **Beecrowd (antigo URI Online Judge)**: Ótimo para iniciantes e treinamento para a Maratona SBC. Resolva as seções de *Iniciante*, *Estruturas e Bibliotecas* e *Grafos*.
2. **CSES Problem Set** (https://cses.fi/problemset/): Considerado o melhor conjunto de problemas para aprender estruturas e algoritmos clássicos.
   - *Introductory Problems*: Sintaxe básica, simulação e busca exaustiva.
   - *Sorting and Searching*: Dois ponteiros, `bisect`, busca binária na resposta.
   - *Dynamic Programming*: DP 1D, 2D, Knapsack, LIS.
   - *Graph Algorithms*: BFS, DFS, Dijkstra, DSU.
   - *Range Queries*: Soma prefixa, Fenwick Tree.
3. **Codeforces**: Plataforma competitiva global com contests semanais de 2 horas. Foque em Div. 3 e Div. 2 (Problemas A, B e C).

---

## 4. Dica de Ouro: PyPy3 vs CPython

Sempre que a plataforma oferecer a opção entre **Python 3 (CPython)** e **PyPy 3**:
- **Escolha PyPy 3** para problemas com muitos loops (`for`, `while`) e cálculos numéricos pesados. O PyPy possui compilador JIT (Just-In-Time) e pode ser até **10x a 50x mais rápido** que o CPython padrão.
- **Escolha CPython 3** se o uso de memória for extremamente crítico (o PyPy consome um pouco mais de memória RAM de base).
