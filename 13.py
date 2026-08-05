# Entrada de datos (jugador 1 y jugador 2)
j1 = input("Jugador 1 - Elige (piedra, papel o tijera): ").strip().lower()
j2 = input("Jugador 2 - Elige (piedra, papel o tijera): ").strip().lower()

# Evaluación de todas las combinaciones posibles
if j1 == j2:
    print(f"Empate: ambos eligieron '{j1}'.")
elif j1 == "piedra":
    if j2 == "tijera":
        print("Gana el Jugador 1 (Piedra aplasta Tijera).")
    elif j2 == "papel":
        print("Gana el Jugador 2 (Papel envuelve Piedra).")
    else:
        print("Elección del Jugador 2 inválida.")
elif j1 == "papel":
    if j2 == "piedra":
        print("Gana el Jugador 1 (Papel envuelve Piedra).")
    elif j2 == "tijera":
        print("Gana el Jugador 2 (Tijera corta Papel).")
    else:
        print("Elección del Jugador 2 inválida.")
elif j1 == "tijera":
    if j2 == "papel":
        print("Gana el Jugador 1 (Tijera corta Papel).")
    elif j2 == "piedra":
        print("Gana el Jugador 2 (Piedra aplasta Tijera).")
    else:
        print("Elección del Jugador 2 inválida.")
else:
    print("Elección del Jugador 1 inválida.")