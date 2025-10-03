#3. Validação de Nome, Idade e Salário

while True:
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    salario = float(input("Digite seu salário: "))

    if len(nome) <= 3:
        print("❌ O nome deve ter mais que 3 caracteres. \n")
        continue

    if idade < 0 or idade > 150:
        print("❌A idade deve estar entre 0  e 150. \n")
        continue

    if salario < 0:
        print("❌ O salário não pode ser negativo. \n")
        continue

    print("\n✅ Dados válidos!")
    print(f"Nome: {nome}")
    print(f"Idade: {idade}")
    print(f"Salário: R$ {salario:.2f} ")
    break