alunos = []

for i in range(3):
    nome = input("Nome do aluno: ")
    idade = int(input("Idade: "))

    notas = []
    for j in range(3):
        nota = float(input("Digite uma nota: "))
        notas.append(nota)

    aluno = {
        "nome": nome,
        "idade": idade,
        "notas": notas
    }

    alunos.append(aluno)

for aluno in alunos:
    media = sum(aluno["notas"]) / 3
    print(aluno["nome"], "- Média:", media)