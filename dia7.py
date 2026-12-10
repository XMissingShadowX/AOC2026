ubicaciones = dict()
duplicados = {}

linea = 0
while True:
    entrada = input()
    linea += 1

    if entrada == "": break

    if "is at" in entrada:
        location, xy = entrada.split(" is at ")
        x, y = xy.split(",")
        coords = (int(x), int(y))
        
        if location in ubicaciones:
            print("Duplicado:", location, "en línea:", linea)

        ubicaciones[location] = coords
    
    if "from" in entrada:
        location, desde = entrada.split(" is ")
        dxy, origen = desde.split(" from ")
        dx, dy = dxy.split(",")
        
        if location in ubicaciones:
            print("Duplicado:", location, "en línea:", linea)

        ubicaciones[location] = [origen, int(dx), int(dy)]
    
    if "between" in entrada:
        location, entre = entrada.split(" is between ")
        coord1, coord2 = entre.split(" and ")
        
        if location in ubicaciones:
            print("Duplicado:", location, "en línea:", linea)

        ubicaciones[location] = [coord1, coord2]         

print("------------------")

coordenadas = dict()

buscar = "X" # <--- esta variable se cambia para encontrar una secuancia para la parte 2

while buscar not in coordenadas:

    cambios = False

    for clave_ubi in ubicaciones:
        if clave_ubi in coordenadas:
            continue
        
        valor_ubi = ubicaciones[clave_ubi]

        for clave, valor in ubicaciones.items():
            if isinstance(valor, tuple):
                coordenadas[clave] = valor
                continue
        
        if len(valor_ubi) == 3:
            origen = valor_ubi[0]
            dx = valor_ubi[1]
            dy = valor_ubi[2]

            if origen in coordenadas:
                coordenadas[clave_ubi] = (
                    coordenadas[origen][0] + dx, 
                    coordenadas[origen][1] + dy
                )
                cambios = True

        if len(valor_ubi) == 2:
            punto1 = valor_ubi[0]
            punto2 = valor_ubi[1] 
            
            if punto1 in coordenadas and punto2 in coordenadas:
                x1 = coordenadas[punto1][0]
                y1 = coordenadas[punto1][1]
                x2 = coordenadas[punto2][0]
                y2 = coordenadas[punto2][1]
                x = (x1 + x2) / 2
                y = (y1 + y2) / 2
                coordenadas[clave_ubi] = (x,y)
                cambios = True

    if cambios == False:
        break    

print("Shovel:", coordenadas["SHOVEL"])
        
# Parte 2
# print("X:", coordenadas["X"])