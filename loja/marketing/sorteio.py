import random

def sortear_brindes(clientes, quantidade):
    return random.sample(clientes, quantidade)

# random.sample() -> selecionar elementos sem reposiçao
# random.choice() -> selecionar um elemento
# random.randint() -> gerar um inteiro aleatório
# random.shuffle() -> embaralhar uma lista