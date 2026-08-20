distancia = float(input('Digite a distância que quer percorrer em quilômetros: '))

if distancia <= 200:
    valor_cobrado = distancia * 0.5
else:
    valor_cobrado = distancia * 0.45

print(f' O valor total da passagem é R${valor_cobrado:.2f}')
