def maior_numero(*numeros):
    return max(numeros)


quantidade = int(input("Quantos números deseja digitar? "))


numeros = []


for i in range(quantidade):
    numero = float(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)


print("O maior número é:", maior_numero(*numeros))