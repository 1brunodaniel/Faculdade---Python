nome_cliente = input('Digite o nome do(a) cliente: ')
sexo = input('Digite o sexo do cliente\nF para feminino\nM para masculino: ').upper()
valor_compra = float(input('Digite o valor da compra: '))

if sexo == 'F':
    desconto = valor_compra * 0.13
    valor_final = valor_compra - desconto
    print(f'Olá {nome_cliente}, com 13% de desconto sua compra ficou R$ {valor_final:.2f}')
elif sexo == 'M':
    desconto = valor_compra * 0.05
    valor_final = valor_compra - desconto
    print(f'Olá {nome_cliente}, com 5% de desconto sua compra ficou R$ {valor_final:.2f}')
else:
    print('Opção inválida')