
promedio = float(input("Ingresa el promedio académico: "))
ingresos = float(input("Ingresa los ingresos familiares ($): "))
distancia = float(input("Ingresa la distancia a la universidad (km): "))

if promedio > 90 and ingresos < 500:
    print("Resultado: Se le otorga Beca Completa.")
elif promedio > 80 and distancia > 50:
    print("Resultado: Se le otorga Beca de Transporte.")
else:
    print("Resultado: No cumple con los requisitos para obtener una beca.")