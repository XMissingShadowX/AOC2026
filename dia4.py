barcodes = []

print("Entrada: ")
while True:
    try:
        linea = input()
        if linea == "":
            break
        barcodes.append(linea)
    except ValueError:
        break

colores = "roygbv"

suma_longs = 0

for barcode in barcodes:
    
    for long_sec in range(len(barcode) + 1):
        
        if long_sec == 0:
            continue

        colores_en_barcode = []  

        # Se guarda lista de colores
        for c in range(long_sec):
            if barcode[c] in colores:
                colores_en_barcode.append(barcode[c])
            else:
                colores_en_barcode.append(None)

        # recorro y comparo si posicion
        funciona = True
        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue

            if colores_en_barcode[i % long_sec] == None:
                colores_en_barcode[i % long_sec] = barcode[i]

            elif barcode[i] != colores_en_barcode[i % long_sec]:
                print("longitud ", long_sec, "no funciona")
                funciona = False
                break

        if funciona:
            suma_longs += long_sec
            break

print(suma_longs)

# PARTE 2

barcode_largo = ""

for barcode in barcodes:
    barcode_largo += barcode

print(barcode_largo)

suma = 0

for long_sec in range(len(barcode_largo) + 1):
        
    if long_sec == 0:
        continue

    colores_en_barcode = []  

    # Se guarda lista de colores
    for c in range(long_sec):
        if barcode_largo[c] in colores:
            colores_en_barcode.append(barcode_largo[c])
        else:
            colores_en_barcode.append(None)

    # recorro y comparo si posicion
    funciona = True
    for i in range(len(barcode_largo)):
        if barcode_largo[i] == "?":
            continue

        if colores_en_barcode[i % long_sec] == None:
            colores_en_barcode[i % long_sec] = barcode_largo[i]

        elif barcode_largo[i] != colores_en_barcode[i % long_sec]:
            print("longitud ", long_sec, "no funciona")
            funciona = False
            break

    if funciona:
        suma += long_sec
        break

print(suma)