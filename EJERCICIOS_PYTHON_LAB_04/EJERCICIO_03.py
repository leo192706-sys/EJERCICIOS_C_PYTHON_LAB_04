
peso = float(input("Ingrese el peso en kg: "))
estatura = float(input("Ingrese la estatura en metros: "))

# Calcular el IMC usando el operador de potencia
imc = peso / (estatura ** 2)

# Redondear a 2 decimales
imc_red = round(imc, 2)

print(f"IMC: {imc_red}")

# Clasificación por rangos
if imc < 18.5:
    print("Bajo peso")
elif imc < 25:
    print("Normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")