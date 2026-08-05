#Conversor a segundos

horas = int(input("Ingresa las horas: "))
minutos = int(input("Ingresa los minutos: "))

segundos_por_horas = horas * 3600
segundos_por_minutos = minutos * 60
total_segundos = segundos_por_horas + segundos_por_minutos

print(f"Total en segundos: {total_segundos} s")
