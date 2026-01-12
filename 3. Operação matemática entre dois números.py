# 3 - Operação matemática entre dois números inteiros
try:
    x = int(input("\nDigite o primeiro número inteiro: "))
    y = int(input("Digite o segundo número inteiro: "))
except ValueError:
    print("Entrada inválida. Usando 0 e 0.")
    x, y = 0, 0
op = input("Escolha a operação (+, -, *, /): ").strip()
if op == "+":
    print("Resultado:", x + y)
elif op == "-":
    print("Resultado:", x - y)
elif op == "*":
    print("Resultado:", x * y)
elif op == "/":
    if y == 0:
        print("Erro: divisão por zero.")
    else:
        print("Resultado:", x / y)
else:
    print("Operação inválida.")
