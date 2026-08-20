ano_nascimento = int(input('Digite o ano de nascimento: '))
idade = 2026 - ano_nascimento

if idade < 18:
    print(f'Idade: {idade}, faltam {18 - idade} anos para se alistar')
elif idade == 18:
    print(f'Idade: {idade} Está no ano de se alistar')
else:
    print(f'Idade: {idade}, já se passaram {idade - 18} anos do alistamento')