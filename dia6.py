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
    
# parte 2
esquinas = []

for valor in manual:
    if len(manual[valor]) == 2:
        esquinas.append(valor)

def busqueda(inicio):

    cola = deque([inicio])
    distancias = {inicio: 0}

    while cola:

        actual = cola.popleft()

        for vecino in manual[actual]:

            if vecino not in distancias:

                distancias[vecino] = distancias[actual] + 1
                cola.append(vecino)

    return distancias

distancias_esq = dict()

for esquina in esquinas:
    distancias_esq[esquina] = busqueda(esquina)

coordenadas = dict()

A = esquinas[0]

distancias = busqueda(A)

adyacentes = []
opuesta = None

L = min(distancias[e] for e in esquinas if e != A)

for esquina in esquinas:
    if esquina == A:
        continue

    if distancias[esquina] == L:
        adyacentes.append(esquina)
    else:
        opuesta = esquina

B = adyacentes[0]        
C = adyacentes[1]
D = opuesta        

print("Esquina A:", A)
print("Esquinas adyacentes:", adyacentes)
print("Esquina opuesta:", D)
print("Lado:", L)

for elemento in manual:

    dist_esq1 = distancias_esq[A][elemento]
    dist_esq2 = distancias_esq[B][elemento]
    dist_esq3 = distancias_esq[C][elemento]

    x = (dist_esq1 - dist_esq2 + L) // 2
    y = (dist_esq1 - dist_esq3 + L) // 2

    coordenadas[elemento] = (x, y)

coordenadas_originales = coordenadas.copy() #coordenadas pasa a ser el sistema correcto

objetivos = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

objetivos_ejemplo = {
    1: (11, 20),
    2: (10, 22),
    3: (12, 20)
}

# objetivos = objetivos_ejemplo

print(coordenadas[1])
print(coordenadas[2])
print(coordenadas[3])

for intercambiar_ejes in [False, True]:
    for inv_x in [1, -1]:
        for inv_y in [1, -1]:

            def transformar(x, y):
                if intercambiar_ejes:
                    x, y = y, x

                return (inv_x * x, inv_y * y)

            x1, y1 = transformar(*coordenadas[1])

            dx = objetivos[1][0] - x1
            dy = objetivos[1][1] - y1

            correcto = True

            for luz in [2, 3]:
                x, y = transformar(*coordenadas[luz])

                if (x + dx, y + dy) != objetivos[luz]:
                    correcto = False
                    break

            if correcto:
                print("Orientación encontrada")
                print("Intercambiar:", intercambiar_ejes)
                print("Signos:", inv_x, inv_y)
                print("Desplazamiento:", dx, dy)

                for elemento, (x, y) in coordenadas.items():
                    x, y = transformar(x, y)
                    coordenadas[elemento] = (x + dx, y + dy)

                break

        if correcto:
            break

    if correcto:
        break

print("coordenadas de luz 2026", coordenadas[2026])