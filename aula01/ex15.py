dias_trabalhados = int(input('Digite a quantidade de dias trabalhados no mês: '))
ganho_dia = 8 * 25
salario = ganho_dia * dias_trabalhados

print(f'O funcionário trabalhos {dias_trabalhados} dias e recebeu o salário de R${salario:.2f}')