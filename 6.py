
lado1 = float(input("Ingresa el primer lado: "))
lado2 = float(input("Ingresa el segundo lado: "))
lado3 = float(input("Ingresa el tercer lado: "))

if lado1 == lado2 and lado2 == lado3:
    print("El triángulo es Equilátero (los 3 lados son iguales).")
elif lado1 != lado2 and lado2 != lado3 and lado1 != lado3:
    print("El triángulo es Escaleno (los 3 lados son diferentes).")
else:
    print("El triángulo es Isósceles (2 lados son iguales y 1 diferente).")