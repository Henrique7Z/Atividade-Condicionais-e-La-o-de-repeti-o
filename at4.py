#4. Manipulação de Frase

# Passo 1: Receber uma frase do usuário
frase = input("Digite uma frase: ")

# Passo 2: Verificar se é apenas letras, apenas números ou os dois
if frase.isalpha():
    print("A frase contém apenas letras.")
elif frase.isdigit():
    print("A frase contém apenas números.")
else:
    print("A frase contém letras e números ou outros caracteres.")

# Passo 3: Renomear uma palavra na frase
palavra_antiga = input("Digite a palavra que deseja substituir: ")
palavra_nova = input("Digite a nova palavra: ")

# Substituição
frase_modificada = frase.replace(palavra_antiga, palavra_nova)
print("Frase após substituição:", frase_modificada)

# Passo 4: Procurar uma palavra na frase modificada
palavra_busca = input("Digite uma palavra para buscar na frase: ")

if palavra_busca in frase_modificada:
    print(f"A palavra '{palavra_busca}' foi encontrada na frase.")
else:
    print(f"A palavra '{palavra_busca}' não foi encontrada na frase.")
