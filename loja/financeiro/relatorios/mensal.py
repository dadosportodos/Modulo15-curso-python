from ...logistica.frete import calcular_frete, exibir_frete

def calcular_fretes_mensais(pedidos):
    total = 0
    
    for valor, estado in pedidos:
        total += calcular_frete(valor, estado)
        
    return exibir_frete(total)