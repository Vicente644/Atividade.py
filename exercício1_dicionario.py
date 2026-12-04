
agenda = {}

while True:
    cpf = input("Digite o CPF (ou 0 para encerrar): ")

    if cpf == "0":
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    telefone = input("Digite o telefone: ")

    agenda[cpf] = {
        'nome': nome,
        'idade': idade,
        'telefone': telefone
    }

print("A AGENDA FOI CADASTRADA")


