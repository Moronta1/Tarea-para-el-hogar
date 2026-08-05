
n1 = float(input("Ingresa el primer número: "))
n2 = float(input("Ingresa el segundo número: "))
n3 = float(input("Ingresa el tercer número: "))

if n1 >= n2 and n2 >= n3:
    print(f"Ordenados de mayor a menor: {n1}, {n2}, {n3}")
elif n1 >= n3 and n3 >= n2:
    print(f"Ordenados de mayor a menor: {n1}, {n3}, {n2}")
elif n2 >= n1 and n1 >= n3:
    print(f"Ordenados de mayor a menor: {n2}, {n1}, {n3}")
elif n2 >= n3 and n3 >= n1:
    print(f"Ordenados de mayor a menor: {n2}, {n3}, {n1}")
elif n3 >= n1 and n1 >= n2:
    print(f"Ordenados de mayor a menor: {n3}, {n1}, {n2}")
else:

    print(f"Ordenados de mayor a menor: {n3}, {n2}, {n1}")