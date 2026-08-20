quantidade = int(input('Quantos cigarros você fuma por dia? '))
anos = int(input('Por quantos anos você já fumou? '))

total_cigarros = quantidade * 365 * anos
minutos_perdidos = total_cigarros * 10
dias_perdidos = minutos_perdidos / 1440

print(f'Você perdeu aproximadamente {dias_perdidos:.2f} dias de vida.')