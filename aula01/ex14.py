quilometros = float(input('Digite a quantidade de quilometros percorridos: '))
dias_alugados = int(input('Digite por quantos dias foi alugado: '))
valor_total = (dias_alugados * 90) + (quilometros * 0.2)

print(f'Quilometros percorridos: {quilometros:.2f}\nDias alugados: {dias_alugados}\nValor total a pagar: R${valor_total:.2f}')