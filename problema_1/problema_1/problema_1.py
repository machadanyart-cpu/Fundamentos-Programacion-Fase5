# Daniel Andres Machado Hernandez
# codigo: 1003383604
# 213022_171
# UNAD - ingenieria de telecomunicaciones



def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    print("INFORME DE COMPROMISO")
    print("-------------------------")
    print("ID Cliente\tCompromiso")

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        compromiso = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente}\t\t{compromiso}")


def main():
    sesiones = [
        [101, 240, 12],
        [102, 45, 5],
        [103, 120, 6],
        [104, 300, 2],
        [105, 180, 8],
        [106, 181, 9],
        [107, 60, 3]
    ]

    mostrar_informe(sesiones)


main()

