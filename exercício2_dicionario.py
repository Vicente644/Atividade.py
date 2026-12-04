dados = {}
copia = {}

while True:
    chave = input("Digite o nome do dado (ou 'sair' para encerrar): ")

    if chave.lower() == "sair":
        break

    valor = input("Digite o valor: ")

    dados[chave] = valor

    copia[chave] = valor

    
    if len(dados) == 5:
        print("Dados do dicionário principal:")
        print(dados)

        dados.clear()

print("Dicionário de backup:")
print(copia)

