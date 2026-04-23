
categoria = input("Ingrese la categoría (A, B, C): ").upper()
anios = int(input("Ingrese los años de servicio: "))
horas = float(input("Ingrese las horas trabajadas: "))

# Determinar tarifa por categoría
if categoria == "A":
    tarifa = 33.50
elif categoria == "B":
    tarifa = 29.80
elif categoria == "C":
    tarifa = 25.70
else:
    tarifa = 0  # categoría no válida

# Calcular sueldo base
sueldo_base = horas * tarifa

# Determinar bonificación por años (condición anidada)
if anios <= 3:
    bonificacion = 0.00
elif anios <= 10:
    bonificacion = 0.10
elif anios <= 17:
    bonificacion = 0.20
else:
    bonificacion = 0.30

# Cálculo final
monto_bono = sueldo_base * bonificacion
sueldo_final = sueldo_base + monto_bono

# Salida
print(f"Sueldo base: S/. {sueldo_base:.2f}")
print(f"Bonificación: S/. {monto_bono:.2f}")
print(f"Sueldo final: S/. {sueldo_final:.2f}")