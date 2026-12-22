from loja.financeiro import formatar_moeda, calcular_desconto, exibir_desconto
from loja.logistica import calcular_frete, exibir_frete
from loja.financeiro.relatorios.mensal import calcular_fretes_mensais


pedidos = [
    (100, "PE"),
    (250, "SP"),
    (150, "RJ")
]

def main():
    valor = 150
    estado = "PE"
    
    desconto = calcular_desconto(valor, 10)
    subtotal = valor - desconto
    frete = calcular_frete(subtotal, estado)
    print(f"Valor original: {formatar_moeda(valor)}")
    print(f"Desconto: {formatar_moeda(desconto)}")
    print(f"Subtotal: {formatar_moeda(subtotal)}")
    print(f"Exibindo desconto: {exibir_desconto(subtotal)}")
    print("\n")
    print(exibir_frete(frete))
    print(f"Calculando fretes: {calcular_fretes_mensais(pedidos)}")
    

if __name__ == "__main__":
    main()
    
    