# 5 - Média de três notas
notas = []
for i in range(1, 4):
    try:
        nota_input = input(f"\nDigite a nota {i}: ").replace(",", ".")
        nota = float(nota_input)

        if nota < 0:
            print("Aviso: Nota negativa foi convertida para positiva.")
            nota = abs(nota)

        if nota > 10:
            print("Aviso: Nota maior que 10 foi limitada a 10.")
            nota = min(nota, 10)

    except ValueError:
        print("Entrada inválida. Usando 0.")
        nota = 0.0

    notas.append(nota)

media = sum(notas) / 3
print("Média:", media)
