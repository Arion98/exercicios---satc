# ex 07 

peso = float(input("Digite seu peso:"))
altura = float(input("Digite sua altura"))

IMC = peso / (altura ** 2)

print("Seu IMC é:", round(IMC, 2))

if IMC < 18.5:
    print("Classificação: Abaixo do peso")
elif 18.5 <= IMC < 24.9:
    print("Classificação: Peso normal")
elif 25 <= IMC < 29.9:
    print("Classificação: Sobrepeso")
else:
    print("Classificação: Obesidade")
