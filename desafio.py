## Send one new user
# nome_valido = False
# salario_valido = False
# bonus_valido = False

salary = False
Name = False
bonus = False



while Name is not True:
    try:
        Name = input("Digite seu nome: ")

        # name empty check
        if len(Name) == 0:
            raise ValueError("O nome não pode estar vazio.")
        # Analise if name contains numbers
        elif Name.isdigit():
            raise ValueError("O nome não deve conter números.")
        else:
            print("Nome válido:", Name)
            Name = True
            print("Nome aceito: ", Name)
    except ValueError as e:
        print(e)

# Salary check

try:
    salary = float(input("Digite o valor do seu salário: "))
    if salary < 0:
        print("Por favor, digite um valor positivo para o salário.")
except ValueError:
    print("Entrada inválida para o salário. Por favor, digite um número.")
    exit()

# Bonus check
try:
    bonus = float(input("Digite o valor do bônus recebido: "))
    if bonus < 0:
        print("Por favor, digite um valor positivo para o bônus.")
except ValueError:
    print("Entrada inválida para o bônus. Por favor, digite um número.")
    exit()

bonus_recebido = 1000 + salary * bonus  # Exemplo simples de KPI

# Imprime as informações para o usuário
print(f"{Name}, seu salário é R${salary:.2f} e seu bônus final é R${bonus_recebido:.2f}.")