#Sistema de descuento por edad

edad = int(input("Ingresa la edad del cliente: "))

precio_base = 10.0

if edad >= 60:
    descuento = precio_base * 0.20
    precio_final = precio_base - descuento
    print(f"Aplica descuento del 20% (Tercera edad).")
    print(f"Descuento aplicado: ${descuento:.2f}")
    print(f"Total a pagar: ${precio_final:.2f}")
else:
    print(f"Total a pagar: ${precio_base:.2f}")