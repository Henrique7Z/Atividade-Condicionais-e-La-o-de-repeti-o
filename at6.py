#6. Produtos de Mercado

produtos = []

for i in range(3):
    nome = input(f"Digite o nome do produto {i+1}: ")
    preco = float(input(f"Digite o preço do produto {i+1}: "))
    produtos.append({"nome": nome, "preco": preco})

print("\n--- Menu ---")
for produto in produtos:
    print(f"Produto: {produto['nome']} - Preço: R${produto['preco']:.2f}")

mais_barato = min(produtos, key=lambda x: x["preco"])
print(f"\nProduto mais barato: {mais_barato['nome']} - R${mais_barato['preco']:.2f}")
