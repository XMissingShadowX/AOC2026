numeros = []

while True:
    try:
        numeros.append(int(input()))
    except ValueError:
        break

conteo = {}
for numero in numeros:
    if numero not in conteo:
        conteo[numero] = 1
    else:
        conteo[numero] += 1

conteo = dict(sorted(conteo.items(), key=lambda item: item[1]))

mult_altos = 1

for i in range(len(conteo) - 1, len(conteo) - 4, -1):
    mult_altos *= list(conteo.keys())[i]

print(mult_altos)

mult_bajos = 1

for i in range(0, 3, 1):
    mult_bajos *= list(conteo.keys())[i]
    print(list(conteo.keys())[i])

print(mult_bajos)

print(conteo)