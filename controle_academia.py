alunos = [
    {
        "nome": "Ana",
        "idade": 28,
        "altura": 1.65,
        "ativo": True,
        "avaliacoes": [8.5, 9.0, 8.2]
    },
    {
        "nome": "Carlos",
        "idade": 22,
        "altura": 1.80,
        "ativo": False,
        "avaliacoes": [7.0, 7.5, 8.0]
    }
]    
def calcular_media(avaliacoes):
    return sum(avaliacoes) / len(avaliacoes)

def listar_ativos(alunos):
    ativos = [aluno for aluno in alunos if aluno['ativo']]
    return ativos    

def exibir_alunos(alunos):
    for aluno in alunos:
        print(f"Nome: {aluno['nome']}")
        print(f"Idade: {aluno['idade']}")
        print(f"Altura: {aluno['altura']}")
        print(f"Ativo: {aluno['ativo']}")
        print("-"*20)    

exibir_alunos(alunos)

listar_ativos(alunos)



for aluno in alunos:
    print(f"Média avaliações: {calcular_media(aluno['avaliacoes']):.2f}")
