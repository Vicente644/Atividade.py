
pessoas = {}
menores = {}

for i in range(3):
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    cpf = input("CPF: ")

    pessoas[nome] = [idade, cpf]

for nome in pessoas:
    if pessoas[nome][0] < 18:
        menores[nome] = pessoas[nome]

for nome in menores:
    del pessoas[nome]

print("Maiores de idade:", pessoas)
print("Menores de idade:", menores)
