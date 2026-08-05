
dia = int(input("Ingresa el día: "))
mes = int(input("Ingresa el mes: "))
anio = int(input("Ingresa el año: "))

es_valida = False

if anio > 0:
    
    if mes >= 1 and mes <= 12:
        
        if mes == 2:
           
            if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
                dias_maximos = 29
            else:
                dias_maximos = 28
        elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
    
            dias_maximos = 30
        else:
            dias_maximos = 31

        if dia >= 1 and dia <= dias_maximos:
            es_valida = True

if es_valida:
    print(f"La fecha {dia}/{mes}/{anio} es VÁLIDA.")
else:
    print(f"La fecha {dia}/{mes}/{anio} es INVÁLIDA.")