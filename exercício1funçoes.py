def calcula_area_circulo(r):
    return(r*r) * 3.14


def calcula_area_triangulo(b, h):
    return(b * h) / 2


def calcula_area_retangulo(b, h):
    return b * h


while True:
    print("CALCULO DAS AREÁS DAS FORMAS GEOMÉTRICAS PLANAS")
    print("""" 01.CIRCULO
    02.TRIÂNGULO
    03.RETÂNGULO
    04. SAIR""""")
    resposta = int(input("Qual área você quer calcular?: "))
    if resposta == 1:
        raio = float(input("Qual o valor do raio?: "))
        area_circulo = calcula_area_circulo(raio)
        print("=" * 28)
        print("A área do circulo é:{}".format(area_circulo))
        print("=" * 28)

    elif resposta == 2:
        base = float(input('Qual o valor da base?: '))
        altura = float(input('Qual o valor da altura?:'))
        area_triangulo = calcula_area_triangulo(base, altura)
        print("=" * 28)
        print("A área do triângulo é:{}".format(area_triangulo))
        print("=" * 28)

    elif resposta == 3:
         base = float(input('Qual o valor da base?: '))
         altura = float(input('Qual o valor da altura?:'))
         area_retangulo = calcula_area_retangulo(base, altura)
         print("=" * 28)
         print("A área do retangulo é:{}".format(area_retangulo))
         print("=" * 28)
         
    elif resposta == 4:
        print("Obrigado pela atenção")
        break