def aprovar_emprestimo(valor_casa, salario, anos):
    prestacao = valor_casa / (anos * 12)
    if prestacao <= salario * 0.30:
        return "Empréstimo APROVADO"
    else:
        return "Empréstimo NEGADO"

valor_casa = float(input("Digite o valor da casa: "))
salario = float(input("Digite o salário do comprador: "))
anos = int(input("Em quantos anos vai pagar? "))

resultado = aprovar_emprestimo(valor_casa, salario, anos)
print(resultado)
