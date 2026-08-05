#Calculadora de propinas


total_cuenta = float(input("Ingresa el total de tu cuenta: "))
porcentaje_propina = float(input("Ingresa el porcentaje de propina (%): "))

propina = total_cuenta * (porcentaje_propina / 100)
total_a_pagar = total_cuenta + propina

print(f"Propina a dejar: ${propina:.2f}")
print(f"Total a pagar: ${total_a_pagar:.2f}")
