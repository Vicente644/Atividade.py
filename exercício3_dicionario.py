
pessoas = {}
menores = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    print(f"\nCadastro da pessoa {i + 1}")

    nome = input("Nome: ")
    idade = int(input("Idade: "))
    cpf = input("CPF: ")

    pessoas[cpf] = {
        "nome": nome,
        "idade": idade,
        "cpf": cpf
    }

# Separando os menores de 18 anos
for cpf, dados in list(pessoas.items()):
    if dados["idade"] < 18:
        menores[cpf] = dados
        del pessoas[cpf]

print("Pessoas maiores de idade:")
print(pessoas)

print("Pessoas menores de idade:")
print(menores)
