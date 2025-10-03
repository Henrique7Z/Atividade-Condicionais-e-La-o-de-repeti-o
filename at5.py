#5. Nome de usuário e senha

while True:
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")
    
    if usuario == senha:
        print("Erro! A senha não pode ser igual ao nome do usuário.")
    else:
        break

print("Usuário e senha cadastrados com sucesso!")

