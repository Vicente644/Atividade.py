
pessoas = {}
menores = {}

for i in range(3):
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

print("Maiores de idade:", pessoas)
print("Menores de idade:", menores)
