
limite_velocidad = float(input("Ingresa el límite de velocidad (km/h): "))
velocidad_actual = float(input("Ingresa la velocidad actual del vehículo (km/h): "))

if velocidad_actual > limite_velocidad:
    
    km_extra = velocidad_actual - limite_velocidad
    

    multa_base = 50.0
    multa_adicional = km_extra * 5.0
    multa_total = multa_base + multa_adicional
    
    print("¡Límite de velocidad excedido!")
    print(f"Kilómetros de exceso: {km_extra:.1f}")
    print(f"Multa a pagar: ${multa_total:.2f}")
else:
    print("Velocidad dentro del límite permitido. No hay multa.")