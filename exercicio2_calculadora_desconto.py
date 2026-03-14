preco = float(input("Digite o preço do produto: "))
desconto = float(input("Digite o percentual de desconto: "))

novo_preco = preco - (preco * desconto / 100)

print("Novo preço:", novo_preco)