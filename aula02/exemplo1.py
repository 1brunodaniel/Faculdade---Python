media = float(input("Digite a média do aluno: "))

if media >= 7.0:
    status = 'Aprovado Direto'
elif media >= 5.0:
    status = 'Em Recuperação'
else:
    status = 'Reprovado'
    
print(f'Situação do aluno: {status}')
