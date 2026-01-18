def verificar_acesso(idade):
    if idade >= 18:
        return "Acesso Liberado"
    else:
        return "Acesso Negado"

idade = int(input("Digite sua idade: "))
resultado = verificar_acesso(idade)
print(resultado)
