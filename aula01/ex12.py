preco_produto = float(input('Digite o preço do produto: '))
desconto = preco_produto * 0.05
preco_descontado = preco_produto - desconto

print(f'O produto com desconto fica R${preco_descontado:.2f}')