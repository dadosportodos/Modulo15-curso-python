import math 

ITENS_POR_CAIXA = 10

def caixas_necessarias(quantidade):
    return math.ceil(quantidade / ITENS_POR_CAIXA)


# math.ceil() -> arredondar para cima
# math.floor() -> arredondar para baixo
# math.sqrt() -> calcular a raiz quadrada
# math.factorial() -> calcular o fatorial