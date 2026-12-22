from loja.inventario import caixas_necessarias
from loja.logistica import calcular_entrega
from loja.marketing import sortear_brindes
from loja.financeiro import resumir_vendas, salvar_relatorio
import sys
import json

def main():
    # Etapa 1 — math
    quantidade = 23
    caixas = caixas_necessarias(quantidade)

    print("=== INVENTÁRIO ===")
    print(f"Caixas necessárias: {caixas}")

    # Etapa 2 — datetime
    entrega = calcular_entrega(5)

    print("\n=== LOGÍSTICA ===")
    print(f"Previsão de entrega: {entrega}")

    # Etapa 3 — random
    clientes = ["Ana", "Bruno", "Carla", "Diego"]
    ganhadores = sortear_brindes(clientes, 2)

    print("\n=== MARKETING ===")
    print(f"Ganhadores: {ganhadores}")
    
    # Etapa 4 - statistics
    print("\n=== ESTATÍSTICAS ===")
    vendas = [150, 220, 80, 300, 100]
    resumo = resumir_vendas(vendas)
    print(f"Resumo de vendas: {resumo}")
    
    # Etapa 5 - sys
    print("\n=== Sys ===")
    if len(sys.argv) > 1:
        turno = sys.argv[1]
    else:
       turno = "geral" 
       
    resumo["turno"] = turno
    
    # Etapa 6 - Json
    relatorio = json.dumps(resumo, indent=4)
    print("\n=== RELATÓRIO JSON ===")
    print(relatorio)

    # Etapa 7 - os
    caminho = salvar_relatorio(resumo)
    print(f"\nRelatório salvo em: {caminho}")

if __name__ == "__main__":
    main()