from ..financeiro.precos import formatar_moeda

def calcular_frete(valor, estado):
    if valor >= 199:
        return 0
    
    match estado:
        case "PE" | "RN" | "AL":
            return 12.90
        case "SP" | "RJ":
            return 24.90
        case _:
            return 34.90
        

def exibir_frete(frete):
    return f"Frete: {formatar_moeda(frete)}"