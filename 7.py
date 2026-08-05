
saldo = 1000.0

monto_retiro = float(input("Ingresa el monto a retirar: "))

if monto_retiro <= saldo and monto_retiro % 10 == 0:
    saldo = saldo - monto_retiro
    print(f"Retiro exitoso. Retiraste: ${monto_retiro:.2f}")
    print(f"Saldo final: ${saldo:.2f}")
else:
    print("Error en la transacción.")
    if monto_retiro > saldo:
        print("Motivo: Fondos insuficientes.")
    if monto_retiro % 10 != 0:
        print("Motivo: El monto debe ser múltiplo de 10.")
    print(f"Saldo sin cambios: ${saldo:.2f}")
    