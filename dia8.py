seed = "mjncshkq"

PW_start = 1405
PW_length = 16

secuencia = seed

l_inicial = 0
c_letras = 1
aux = ""
while len(secuencia) < (PW_start + PW_length):

    aux = ""
    for i in range(c_letras):
        aux += secuencia[l_inicial + i]
    #print(aux)

    secuencia += aux[::-1]

    l_inicial += 1
    c_letras += 1

print("contraseña p1:", secuencia[PW_start - 1 : PW_start + PW_length - 1])

# parte 2

longitud = len(seed)
paso = 1

while longitud <  PW_start + PW_length: # 100000000000000
    longitud += paso
    paso += 1

longitud_final = longitud
paso_final = paso - 1

print("Longitud final:", longitud_final)
print("Último paso:", paso_final)

def buscar_caracter(posicion, paso, longitud):

    while paso > 0:

        longitud_anterior = longitud - paso

        if posicion >= longitud_anterior:
            posicion = longitud_anterior + 2 * paso - 2 - posicion

        longitud = longitud_anterior
        paso -= 1

    return seed[posicion]

contraseña = ""
posicion_inicial = PW_start  - 1 # + 100000000000000

for i in range(PW_length):
    caracter = buscar_caracter(posicion_inicial + i, paso_final, longitud_final)

    contraseña += caracter

print("Contraseña p2:", contraseña)