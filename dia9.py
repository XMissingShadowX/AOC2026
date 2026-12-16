matriz = []
while True:
    try:
        linea = input()
        if linea == "": break
        matriz.append(list(linea))
    except EOFError:
        break

filas = len(matriz)
columnas = len(matriz[0])

conexiones = {
    "|": "UD",
    "-": "LR",      # U = arriba
    "F": "DR",      # D = abajo
    "7": "DL",      # L = izquierda
    "L": "UR",      # R = derecha
    "J": "UL",
}

opuesta = {"U": "D", "D": "U", "R": "L", "L": "R"}
direcciones = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}    

cambios = True
while cambios:
    cambios = False

    for f in range(filas):
        for c in range(columnas):
            
            if matriz[f][c] != ".":
                continue

            conecta = set()
            no_conecta = set()

            for direccion, (df, dc) in direcciones.items():
                ff, cc = f + df, c + dc
               
                if ff < 0 or ff >=len(matriz) or cc < 0 or cc >= len(matriz[0]) or matriz[ff][cc] == "#":
                    no_conecta.add(direccion)
                
                elif matriz[ff][cc] == ".":
                    continue
                
                elif opuesta[direccion] in conexiones[matriz[ff][cc]]:
                    conecta.add(direccion)

                else:
                    no_conecta.add(direccion)

            if len(conecta) == 2:
                elegidas = conecta
            elif len(no_conecta) == 2:
                elegidas = {"U", "D", "L", "R"} - no_conecta
            else:
                continue

            for conexion, letras in conexiones.items():
                set_letras = set(letras)
                if elegidas == set_letras:
                    pieza = conexion
                    matriz[f][c] = pieza
                    cambios = True
                    break

m = ""
for fil in range(len(matriz)):
    for col in range(len(matriz[0])):
        m += matriz[fil][col]
    m += "\n"

# print(m)

base = 0

suma = 0

for f in range(filas):
    for c in range(columnas):
        trazo = 0
        base = 0
        if matriz[f][c] == "|":
            base = 2
        if matriz[f][c] == "-":
            base = 3
        if matriz[f][c] == "F":
            base = 5
        if matriz[f][c] == "7":
            base = 7
        if matriz[f][c] == "L":
            base = 11
        if matriz[f][c] == "J":
            base = 13

        trazo = 1 + f + 1000 * c
        suma += base * trazo

print("tiempo de impresion:", suma)