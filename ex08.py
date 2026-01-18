valor_casa = float(input("Digite o valor da casa: "))
salario = float(input("Digite o salário do comprador: "))
anos = int(input("Em quantos anos vai pagar? "))

prestacao = valor_casa / (anos * 12)

if prestacao <= salario * 0.30:
    print("Empréstimo APROVADO")
else:
    print("Empréstimo NEGADO")
