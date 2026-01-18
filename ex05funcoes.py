def calcular_reajuste(salario):
    if salario <= 1500:
        return salario * 1.15
    else:
        return salario * 1.10

salario = float(input("Digite o salário do funcionário: "))
novo_salario = calcular_reajuste(salario)

print(f"Novo salário: R$ {novo_salario:.2f}")
