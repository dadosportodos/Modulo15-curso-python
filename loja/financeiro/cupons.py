from .precos import formatar_moeda

def calcular_desconto(valor, percentual):
    return valor * percentual / 100

def exibir_desconto(desconto):
    return f"Desconto: {formatar_moeda(desconto)}"

