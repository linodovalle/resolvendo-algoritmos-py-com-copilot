# 6 - Verificar palíndromo
palavra = input("\nDigite uma palavra ou frase para verificar palíndromo: ")
limp = "".join(ch.lower() for ch in palavra if ch.isalnum())
if limp == limp[::-1] and limp != "":
    print("É palíndromo.")
else:
    print("Não é palíndromo.")

# socorram me subi no onibus em marrocos
