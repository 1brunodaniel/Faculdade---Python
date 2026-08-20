nome_cliente = input('Digite o nome do(a) cliente: ')

while True:
    sexo = input('Digite o sexo do cliente\nF para feminino\nM para masculino: ').upper()

    if sexo == 'F' or sexo == 'M':
        break

    print('Opção inválida! Tente novamente.')

valor_compra = float(input('Digite o valor da compra: '))

if sexo == 'F':
    valor_final = valor_compra - (valor_compra * 0.13)
    print(f'Olá {nome_cliente}, com 13% de desconto sua compra ficou R$ {valor_final:.2f}')
else:
    valor_final = valor_compra - (valor_compra * 0.05)
    print(f'Olá {nome_cliente}, com 5% de desconto sua compra ficou R$ {valor_final:.2f}')