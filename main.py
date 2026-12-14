# JUEGO PIEDRA PAPEL TIJERA COMPLETO

import random

# IMPORTAR LAS FUNCIONES DEL ARCHIVO DE MENUS
from menus import (
    mostrar_menu,
    solicitar_opcion,
    mostrar_estadisticas,
    mostrar_historial,
    mostrar_despedida
)


# FUNCION PARA GENERAR LA SELECCION ALEATORIA DE LA COMPUTADORA
def obtener_seleccion_computadora(opciones_validas):

    computadora = random.choice(opciones_validas)
    return computadora


# FUNCION PARA DETERMINAR EL RESULTADO DE LA PARTIDA
def determinar_resultado(usuario, computadora, combinaciones_ganadoras):

    if usuario == computadora:
        return "EMPATE"

    elif (usuario, computadora) in combinaciones_ganadoras:
        return "¡GANASTE!"

    else:
        return "¡PERDISTE!"


# FUNCION PARA ACTUALIZAR LAS ESTADISTICAS DEL JUEGO
def actualizar_estadisticas(resultado, estadisticas):

    if resultado == "¡GANASTE!":
        estadisticas["VICTORIAS"] += 1

    elif resultado == "¡PERDISTE!":
        estadisticas["DERROTAS"] += 1

    else:
        estadisticas["EMPATES"] += 1


# FUNCION PARA REGISTRAR CADA PARTIDA EN EL HISTORIAL
def registrar_partida(historial_partidas, usuario, computadora, opciones, resultado):

    partida = {
        "usuario": opciones[usuario],
        "computadora": opciones[computadora],
        "resultado": resultado
    }

    historial_partidas.append(partida)


# FUNCION PRINCIPAL DEL JUEGO
def jugar():

    # DICCIONARIO CON LAS OPCIONES DISPONIBLES DEL JUEGO
    opciones = {
        1: "PIEDRA",
        2: "PAPEL",
        3: "TIJERA"
    }

    # TUPLA CON LAS OPCIONES NUMERICAS VALIDAS
    opciones_validas = (1, 2, 3)

    # TUPLA CON LAS COMBINACIONES QUE PERMITEN GANAR
    combinaciones_ganadoras = (
        (1, 3),
        (2, 1),
        (3, 2)
    )

    # DICCIONARIO PARA REGISTRAR LAS ESTADISTICAS
    estadisticas = {
        "VICTORIAS": 0,
        "DERROTAS": 0,
        "EMPATES": 0
    }

    # LISTA PARA ALMACENAR EL HISTORIAL DE PARTIDAS
    historial_partidas = []

    # CICLO PRINCIPAL DEL PROGRAMA
    while True:

        # MOSTRAR EL MENU PRINCIPAL
        mostrar_menu()

        # SOLICITAR LA OPCION DEL USUARIO
        usuario = solicitar_opcion()

        # COMPROBAR SI LA OPCION INGRESADA ES VALIDA
        if usuario is None:
            continue

        # COMPROBAR SI EL USUARIO DESEA SALIR
        if usuario == 4:
            break

        # VALIDAR LA OPCION INGRESADA
        if usuario not in opciones:

            print("OPCION INVALIDA / INTENTA NUEVAMENTE")
            continue

        # GENERAR LA SELECCION ALEATORIA DE LA COMPUTADORA
        computadora = obtener_seleccion_computadora(opciones_validas)

        # MOSTRAR LAS SELECCIONES REALIZADAS
        print("\nTU SELECCION:", opciones[usuario])
        print("SELECCION DE LA COMPUTADORA:", opciones[computadora])

        # DETERMINAR EL RESULTADO DE LA PARTIDA
        resultado = determinar_resultado(
            usuario,
            computadora,
            combinaciones_ganadoras
        )

        print("\nRESULTADO:", resultado)

        # ACTUALIZAR LAS ESTADISTICAS
        actualizar_estadisticas(resultado, estadisticas)

        # REGISTRAR LA PARTIDA EN EL HISTORIAL
        registrar_partida(
            historial_partidas,
            usuario,
            computadora,
            opciones,
            resultado
        )

    # MOSTRAR LAS ESTADISTICAS FINALES
    mostrar_estadisticas(estadisticas)

    # MOSTRAR EL HISTORIAL DE PARTIDAS
    mostrar_historial(historial_partidas)

    # MOSTRAR EL MENSAJE DE DESPEDIDA
    mostrar_despedida()


# EJECUTAR EL PROGRAMA PRINCIPAL
if __name__ == "__main__":
    jugar()
