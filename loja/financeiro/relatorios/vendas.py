import statistics

def resumir_vendas(vendas):
    return {
        "quantidade": len(vendas),
        "total": sum(vendas),
        "ticket_medio": statistics.mean(vendas),
        "mediana": statistics.median(vendas)
    }