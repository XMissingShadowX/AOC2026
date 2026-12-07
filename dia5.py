import re

teclas = input("Secuencia: \n")

# Guardar teclas en matriz
botones = re.findall(r'\[([^\]]+)\]', teclas)

def boton_pulsado(num, boton):

    if boton.isdigit():
        if num == 0:
            return int(boton)
        return int(str(num) + boton)

    # Multiplicar
    if boton.startswith("*"):
        return num * int(boton[1:])

    # Dividir
    if boton.startswith("/"):
        return num // int(boton[1:])

    # Convertir a octal
    if boton == "oct":
        return int(oct(num)[2:])

    # Retroceso
    if boton == "bksp":
        return num // 10

    # Reemplazar dígitos
    if "->" in boton:
        a, b = boton.split("->")
        return int(str(num).replace(a, b))

    return num
    
print(botones)

encontrados_totales = {0}
encontrados_ciclo = {0}

# leer botones por cada cantidad de pulsaciones
for veces_presionadas in range(3):

    siguiente_set = set()

    for num in encontrados_ciclo:
        for boton in botones:

            resultado = boton_pulsado(num, boton)
            siguiente_set.add(resultado)

    encontrados_totales.update(siguiente_set)
    encontrados_ciclo = siguiente_set

print("Suma P1:" , sum(encontrados_totales))

#parte 2
encontrados_totales = {0}
encontrados_ciclo = {0}

while len(encontrados_ciclo) > 0:

    siguiente_set = set()

    for num in encontrados_ciclo:
        for boton in botones:

            resultado = boton_pulsado(num, boton)

            if resultado > 9999:
                resultado = num

            siguiente_set.add(resultado)

    nuevos = siguiente_set - encontrados_totales

    encontrados_totales.update(nuevos)
    encontrados_ciclo = nuevos

print("Suma P2:", sum(encontrados_totales))