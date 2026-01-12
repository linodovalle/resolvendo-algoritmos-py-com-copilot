# 4 - Par ou ímpar
try:
    num = int(input("\nDigite um número inteiro para verificar par/ímpar: "))
    print("Par" if num % 2 == 0 else "Ímpar")
except ValueError:
    print("Entrada inválida.")
