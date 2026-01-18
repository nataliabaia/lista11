def calcular_media(n1, n2, n3, n4):
    return (n1 + n2 + n3 + n4) / 4

def verificar_situacao(media):
    if media >= 7.0:
        return "Aprovado"
    else:
        return "Reprovado"

nome = input("Digite o nome do aluno: ")

nota1 = float(input("Digite a 1ª nota: "))
nota2 = float(input("Digite a 2ª nota: "))
nota3 = float(input("Digite a 3ª nota: "))
nota4 = float(input("Digite a 4ª nota: "))

media = calcular_media(nota1, nota2, nota3, nota4)
situacao = verificar_situacao(media)

print(f"{nome} foi {situacao} com média {media:.2f}")
