
kwh = float(input("Ingresa el consumo en kWh: "))

if kwh <= 100:
    # Todo el consumo entra en el primer tramo ($0.50/kWh)
    costo_tramo1 = kwh * 0.50
    costo_tramo2 = 0.0
    costo_tramo3 = 0.0
elif kwh <= 300:
    # Primeros 100 kWh a $0.50 + el sobrante sobre 100 a $1.00
    costo_tramo1 = 100 * 0.50
    costo_tramo2 = (kwh - 100) * 1.00
    costo_tramo3 = 0.0
else:
    # Primeros 100 kWh a $0.50 + siguientes 200 kWh (de 101 a 300) a $1.00
    # + el sobrante sobre 300 a $1.50
    costo_tramo1 = 100 * 0.50
    costo_tramo2 = 200 * 1.00
    costo_tramo3 = (kwh - 300) * 1.50

total_factura = costo_tramo1 + costo_tramo2 + costo_tramo3

print(f"Consumo total: {kwh:.2f} kWh")
print(f"Tramo 1 (0 - 100 kWh @ $0.50): ${costo_tramo1:.2f}")
print(f"Tramo 2 (101 - 300 kWh @ $1.00): ${costo_tramo2:.2f}")
print(f"Tramo 3 (301+ kWh @ $1.50): ${costo_tramo3:.2f}")
print("----------------------------------------------")
print(f"Total a pagar: ${total_factura:.2f}")