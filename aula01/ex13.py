salario_antigo = float(input('Digite o salário antigo pra mostrar o novo salário: '))
aumento = salario_antigo * 0.15
salario_novo = salario_antigo + aumento

print(f'Salário antigo: {salario_antigo:.2f}')
print(f'Salário novo: {salario_novo:.2f}')
print(f'Aumento de {aumento:.2f}')