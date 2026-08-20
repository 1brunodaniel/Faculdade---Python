ano_nascimento = int(input('Digite o seu ano de nascimento: '))
idade = 2026 - ano_nascimento

if idade >= 70:
    print(f'Sua idade é {idade}. Pode votar, mas não é obrigatório')
elif idade >= 18:
    print(f'Sua idade é {idade}. Voto obrigatório')
elif idade >= 16:
    print(f'Sua idade é {idade}. Pode votar, mas não é obrigatório')
else:
    print(f'Sua idade é {idade}. Não vota')
