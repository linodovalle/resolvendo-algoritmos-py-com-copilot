# 2 - Repetir string n vezes
s = input("\nDigite uma string: ")
try:
    n = int(input("Digite um número inteiro (quantas vezes repetir): "))
except ValueError:
    print("Entrada inválida. Usando 1.")
    n = 1
print("Resultado:", s * n)
