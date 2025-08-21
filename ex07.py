# ex 07 
nome = input("Digite seu nome:")
peso = float(input("Digite seu peso:"))
altura = float(input("Digite sua altura"))

IMC = peso / (altura ** 2)

print("Nome do atleta é:",nome)
print("Seu IMC é:",IMC)

if IMC < 18.5:
    print("Classificação: Abaixo do peso")
elif 18.5 <= IMC < 24.9:
    print("Classificação: Peso normal")
elif 25 <= IMC < 29.9:
    print("Classificação: Sobrepeso")
else:
    print("Classificação: Obesidade")
