velocidade = int(input('Digite a velocidade do carro: '))
valor_multa = (velocidade - 80) * 5

if velocidade > 80:
    print(f'Sua velocidade foi {velocidade} km/h e você foi multado em R$ {valor_multa:.2f}')
else:
    print(f'Sua velocidade foi {velocidade} km/h e você está dentro da lei')