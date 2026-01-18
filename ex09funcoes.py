from datetime import date

def categoria_natacao(ano_nascimento):
    ano_atual = date.today().year
    idade = ano_atual - ano_nascimento

    if idade <= 9:
        return "MIRIM"
    elif idade <= 14:
        return "INFANTIL"
    elif idade <= 19:
        return "JÚNIOR"
    elif idade <= 25:
        return "SÊNIOR"
    else:
        return "MASTER"

ano_nascimento = int(input("Digite o ano de nascimento do atleta: "))
print("Categoria:", categoria_natacao(ano_nascimento))
