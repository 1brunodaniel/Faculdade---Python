lado1 = float(input('Digite o comprimento do primeiro segmento de reta: '))
lado2 = float(input('Digite o comprimento do segundo segmento de reta: '))
lado3 = float(input('Digite o comprimento do terceiro segmento de reta: '))

if lado1 < (lado2 + lado3) and lado2 < (lado1 + lado3) and lado3 < (lado1 + lado2):
    print(f'Lado 1: {lado1}\nLado 2: {lado2}\nLado 3 {lado3}\nPode formar triangulo')
else:
    print('Não forma triângulo')