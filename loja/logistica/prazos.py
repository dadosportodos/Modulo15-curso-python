from datetime import date, timedelta

def calcular_entrega(dias):
    hoje = date.today()
    entrega = hoje + timedelta(days=dias)
    
    return entrega.strftime("%d/%m/%Y")

# date.today() -> obtém a data atual
# timedelta(days=dias) -> representa uma duração ou um intervalo de tempo 
# strftime() -> transforma uma data em uma string formatada