
sesiones = [
    [101, 240, 12],
    [102, 45, 5],
    [103, 120, 6],
    [104, 200, 7],
    [105, 50, 2]
]


def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"



print("INFORME DE COMPROMISO DE CLIENTES")
print("----------------------------------")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente,
          "- Compromiso:", clasificacion)
