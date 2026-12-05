waypoints = "roygbv"

entrada = input("Secuencia de inputs: ")

contTotal = 0

letraActual = 0

for char in entrada:
    for i in range(len(waypoints)):
        letraActual += 1
        if letraActual == 6:
            letraActual = 0
        if char == waypoints[letraActual]:
            contTotal += i + 1
            break
        
print(contTotal)

orden = {
    "r": 1,
    "v": 2,
    "b": 3,
    "g": 4,
    "y": 5,
    "o": 6
}

entradaLarga = sorted(entrada, key=lambda x: orden.get(x, 999))
larga = ""
for char in entradaLarga:
    larga += char

print(larga)


contTotalLarga = 0

letraActualLarga = 0

for char in larga:
    for i in range(len(waypoints)):
        letraActualLarga += 1
        if letraActualLarga == 6:
            letraActualLarga = 0
        if char == waypoints[letraActualLarga]:
            contTotalLarga += i + 1
            break
        
print(contTotalLarga)