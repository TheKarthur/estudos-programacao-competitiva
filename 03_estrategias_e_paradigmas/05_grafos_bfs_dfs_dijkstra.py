from collections import deque, defaultdict
import heapq

"""
MÓDULO DE PARADIGMAS 05: ALGORITMOS EM GRAFOS (BFS, DFS, DIJKSTRA)

Grafos representam relacionamentos entre entidades (vértices e arestas).
1. BFS: Busca em Largura (Menor caminho em grafos sem peso / peso uniforme).
2. DFS: Busca em Profundidade (Componentes conexos, ciclos, ordenação topológica).
3. Dijkstra: Menor caminho com Pesos Positivos usando Fila de Prioridade (Heap).
"""

def bfs_shortest_path(n, adj, start_node):
    """
    BFS em O(V + E): Calcula o menor número de arestas da origem até todos os outros nós.
    Retorna vetor `dist` onde dist[u] é a menor distância até u.
    """
    dist = [-1] * n
    dist[start_node] = 0
    q = deque([start_node])
    
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
                
    return dist

def dfs_connected_components(n, adj):
    """
    DFS Iterativo (evita estouro de pilha de recursão): Conta quantos componentes conexos existem.
    """
    visited = [False] * n
    components_count = 0
    
    for i in range(n):
        if not visited[i]:
            components_count += 1
            # DFS Iterativo usando pilha
            stack = [i]
            visited[i] = True
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)
                        
    return components_count

def dijkstra(n, adj_weighted, start_node):
    """
    Dijkstra em O((V + E) log V): Menor caminho com pesos não-negativos.
    adj_weighted[u] é uma lista de tuplas (v, peso).
    """
    INF = float('inf')
    dist = [INF] * n
    dist[start_node] = 0
    
    # Heap armazena tuplas (distancia_atual, no)
    pq = [(0, start_node)]
    
    while pq:
        d, u = heapq.heappop(pq)
        
        # Se a distância extraída for maior que a registrada, é um estado desatualizado
        if d > dist[u]:
            continue
            
        for v, weight in adj_weighted[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))
                
    return dist


def demonstracao_grafos():
    n = 6 # Vértices 0 a 5
    
    # 1. Teste de BFS (Sem peso)
    adj_sem_peso = defaultdict(list)
    arestas = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)] # Nó 5 fica isolado
    for u, v in arestas:
        adj_sem_peso[u].append(v)
        adj_sem_peso[v].append(u)
        
    dist_bfs = bfs_shortest_path(n, adj_sem_peso, 0)
    print(f"Distâncias BFS a partir do nó 0: {dist_bfs}")
    assert dist_bfs[0] == 0 and dist_bfs[3] == 2 and dist_bfs[5] == -1

    # 2. Teste de DFS (Componentes Conexos)
    comp_count = dfs_connected_components(n, adj_sem_peso)
    print(f"Número de componentes conexos: {comp_count}")
    assert comp_count == 2 # Grupo {0,1,2,3,4} e isolado {5}

    # 3. Teste de Dijkstra (Com peso)
    adj_com_peso = defaultdict(list)
    arestas_peso = [
        (0, 1, 4), (0, 2, 2),
        (2, 1, 1), (1, 3, 1),
        (2, 3, 8), (3, 4, 3)
    ]
    for u, v, w in arestas_peso:
        adj_com_peso[u].append((v, w))
        adj_com_peso[v].append((u, w))
        
    dist_dijkstra = dijkstra(n, adj_com_peso, 0)
    print(f"Distâncias mínimas Dijkstra a partir do nó 0: {dist_dijkstra}")
    # Caminho 0 -> 2 -> 1 (custo 2+1=3) é melhor que 0 -> 1 (custo 4)!
    assert dist_dijkstra[1] == 3 and dist_dijkstra[4] == 7

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 05: GRAFOS (BFS, DFS, DIJKSTRA) ===")
    demonstracao_grafos()
    print("=== MÓDULO 05 EXECUTADO COM SUCESSO ===")
