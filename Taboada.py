# Entradade dados
numero = int(input("Digite um número para ver sua taboada: "))
#Taboada
print("Tabuada do", numero)
for i in range(1, 101):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
