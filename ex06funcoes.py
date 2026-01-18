def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    else:
        return "Sobrepeso"

peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

imc = calcular_imc(peso, altura)
categoria = classificar_imc(imc)

print(categoria)
