import os
import json

def salvar_relatorio(dados):
    os.makedirs("relatorios_gerados", exist_ok=True)

    caminho = os.path.join(
        "relatorios_gerados",
        "fechamento.json"
    )
    
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)
        
    return caminho

# json.dumps() -> converter um objeto python em um texto json
# json.loads() -> ler uma string json
# json.dump() -> Escrever um Json em um arquivo aberto
# json.load() -> Ler Json de um arquivo aberto