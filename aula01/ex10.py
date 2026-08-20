largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))
area = largura * altura
litro = area / 2

print(f'Com uma área de {area:.2f} m², você precisará de {litro:.2f} l de tinta')