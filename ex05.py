salario = float(input("Digite o salário do funcionário: "))

if salario <= 1500:
    novo_salario = salario * 1.15
else:
    novo_salario = salario * 1.10

print(f"Novo salário: R$ {novo_salario:.2f}")
