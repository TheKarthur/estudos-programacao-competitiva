"""
MÓDULO DE PARADIGMAS 03: BUSCA BINÁRIA NA RESPOSTA (BINARY SEARCH ON ANSWER)

Em muitos problemas de maratona, a pergunta é: "Qual o MENOR valor de X que satisfaz
uma condição C?" ou "Qual o MAIOR valor de Y que é possível?".
Se a propriedade for Monotônica (isto é, se X funciona, todos os valores > X também funcionam),
podemos usar Busca Binária no espaço de respostas!
"""

def min_eating_speed(piles, h):
    """
    Problema Clássico (Koko Eating Bananas):
    Temos pilhas de bananas `piles`. Queremos encontrar a velocidade mínima K (bananas/hora)
    para comer todas as bananas dentro de H horas.
    
    Espaço de Busca: K varia de 1 até max(piles).
    Propriedade Monotônica: Se K bananas/hora é suficiente, qualquer velocidade > K também é.
    """
    def check(k):
        """Verifica se é possível comer todas as bananas com velocidade K em <= H horas."""
        horas_necessarias = 0
        for p in piles:
            # Teto da divisão: (p + k - 1) // k
            horas_necessarias += (p + k - 1) // k
        return horas_necessarias <= h

    low = 1
    high = max(piles)
    ans = high

    while low <= high:
        mid = (low + high) // 2
        
        if check(mid):
            ans = mid      # mid é viável, tentar achar um K ainda menor à esquerda
            high = mid - 1
        else:
            low = mid + 1  # mid não é suficiente, precisamos de uma velocidade maior

    return ans

def demonstracao_busca_binaria_resposta():
    pilhas = [3, 6, 7, 11]
    h = 8
    vel_minima = min_eating_speed(pilhas, h)
    print(f"Pilhas: {pilhas}, Limite de horas H: {h}")
    print(f"Velocidade mínima K encontrada por Busca Binária na Resposta: {vel_minima} bananas/hora")
    assert vel_minima == 4

if __name__ == '__main__':
    print("=== TESTANDO MÓDULO 03: BUSCA BINÁRIA NA RESPOSTA ===")
    demonstracao_busca_binaria_resposta()
    print("=== MÓDULO 03 EXECUTADO COM SUCESSO ===")
