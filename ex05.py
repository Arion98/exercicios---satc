# ex 4


valorA = float(input("Digite o valor A: "))
valorB = float(input("Digite o valor B: "))

soma = valorA + valorB
subtracao = valorA - valorB
multiplicacao = valorA * valorB

if valorB != 0:
    divisao = valorA / valorB
else:
    divisao = "Não é possível dividir por zero."

print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
print(f"Divisão: {divisao}")
