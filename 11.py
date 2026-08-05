
salario = float(input("Ingresa tu salario (bs: "))

if salario <= 10000:
    impuesto = 0.0
elif salario <= 30000:

    impuesto = (salario - 10000) * 0.10
else:

    impuesto = (20000 * 0.10) + ((salario - 30000) * 0.20)

total_a_pagar = salario - impuesto

print(f"Salario bruto: bs{salario:.2f}")
print(f"Impuesto retenido: bs{impuesto:.2f}")
print(f"Salario neto a cobrar: bs{total_a_pagar:.2f}")