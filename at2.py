#2. Cardápio da Lanchonete

print("-----------Cardáíio-----------")
print("100 | Cachorro quente | R$5,00")
print("101 | Hamburguer | R$10,00")
print("102 | Coxinha | R$4,00")
print("--------------------------------")

codigo = int(input("Digite o codigo do item desejado: "))
quantidade = int(input("Digite a quantidade:"))

if codigo == 100:
    preco = 5.00
    item = "Cachorro quente"
elif codigo == 101:
    preco = 10
    item = "Hamburguer"
elif codigo == 102:
    preco = 4.00
    item = "Coxinha"
else:
    preco = 0
    item = "Inválido"

if preco != 0:
    total = preco * quantidade
    print(f"Você pediu{quantidade}x{item}.")
    print(f"Valor total: R$ {total:.2f}")
else:
    print("Código inválido! Tente novamente.")