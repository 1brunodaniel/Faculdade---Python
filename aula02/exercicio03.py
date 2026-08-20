nome_aluno = input('Digite o seu nome: ')
primeira_nota = float(input('Digite a primeira nota: '))
segunda_nota = float(input('Digite a segunda nota: '))
media = (primeira_nota + segunda_nota) / 2

if media >= 7:
    status = "Bom aproveitamento, aprovado"
elif media >= 5:
    status = "Está de recuperação"
else:
    status = "Reprovado"
    
print (f'Olá {nome_aluno}, sua média é {media:.2f}, {status}')