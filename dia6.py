from collections import deque

manual = {}

while True:
    entrada = input()

    if entrada == "": break
    
    valor, conexiones = entrada.split("-")

    valor = int(valor)
    conexiones = list((map(int, conexiones.split(","))))

    if valor not in manual:
        manual[valor] = []

    for conexion in conexiones:
        if conexion not in manual:
            manual[conexion] = []

        manual[valor].append(conexion)
        manual[conexion].append(valor)

print(manual)

excentricidades = dict()

for valor in manual:

    cola = deque([valor])
    visitados = {valor}
    distancias = {valor: 0}

    while cola:

        actual = cola.popleft()

        for vecino in manual[actual]:

            if vecino not in visitados:

                visitados.add(vecino)
                cola.append(vecino)

                distancias[vecino] = distancias[actual] + 1

    excentricidades[valor] = max(distancias.values())

print ()
centro = next((k for k, v in excentricidades.items() if v == min(excentricidades.values())), None)
print ("el centro de la matriz es: ", centro)
    