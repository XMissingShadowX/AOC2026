matriz = []
matriz_linea = []

print("Lista: ")
while True:
    try:
        linea = input()
        if linea == "":
            break
        for c in linea:
            matriz_linea.append(c)
        matriz.append(matriz_linea)
        matriz_linea = []
        
    except EOFError:
        break

cont = 0

for mat_int in range(len(matriz)):
    for elemento in range(len(matriz[mat_int])):
        if matriz[mat_int][elemento] == "#":
            for i in range(150):
                try:
                    if ((matriz[mat_int][elemento + i + 1] == "#") and (matriz[mat_int + i + 1][elemento] == "#") 
                        and (matriz[mat_int + i + 1][elemento + i + 1] == "#")):
                        cont += 1
                except IndexError:
                    break

print(len(matriz), len(matriz[0]))
print("parte 1: ", cont)

# PARTE 2 FALTA OPTIMIZAR
cont = 0                
for mat_int in range(len(matriz)):
    for elemento in range(len(matriz[mat_int])):
        if matriz[mat_int][elemento] == "#":
            
            for dx in range(-len(matriz), len(matriz[0])):
                for dy in range(-len(matriz), len(matriz[0])):
                    
                    if dx == 0 and dy == 0:
                        continue

                    A = matriz[mat_int][elemento]
                    Ax = mat_int
                    Ay = elemento
                    B = C = D = ""

                    if (mat_int + dy >= 0 and 
                        mat_int + dy < len(matriz) and 
                        elemento + dx >= 0 and 
                        elemento + dx < len(matriz[mat_int])):
                        
                        B = matriz[mat_int + dy][elemento + dx]
                        Bx = mat_int + dy
                        By = elemento + dx
                    
                    if (mat_int + dx >= 0 and 
                        mat_int + dx < len(matriz) and 
                        elemento - dy >= 0 and 
                        elemento - dy < len(matriz[mat_int])):

                        C = matriz[mat_int + dx][elemento - dy]
                        Cx = mat_int + dx
                        Cy = elemento - dy

                    if (mat_int + dx + dy >= 0 and
                        mat_int + dx + dy < len(matriz) and
                        elemento + dx - dy >= 0 and
                        elemento + dx - dy < len(matriz[0])):

                        Dx = mat_int + dx + dy
                        Dy = elemento + dx - dy
                        # print("Fila:", Dx, "Columnas:", len(matriz))
                        # print("Columna:", Dy, "Longitud de fila:", len(matriz[Dx]))

                        D = matriz[mat_int + dx + dy][elemento + dx - dy]
                                                

                    if A == "#" and B == "#" and C == "#" and D == "#":
                        if (Ax,Ay) < (Bx, By) and (Ax,Ay) < (Cx, Cy) and (Ax,Ay) < (Dx, Dy): 
                            cont += 1

print("parte 2: ", cont)