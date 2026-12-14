# ARCHIVO DE MENUS DEL JUEGO PIEDRA, PAPEL O TIJERA


# FUNCION PARA MOSTRAR EL MENU PRINCIPAL
def mostrar_menu():

    print("\n===== PIEDRA, PAPEL O TIJERA =====")
    print("1. PIEDRA")
    print("2. PAPEL")
    print("3. TIJERA")
    print("4. SALIR DEL JUEGO Y MOSTRAR ESTADISTICAS")


# FUNCION PARA SOLICITAR LA OPCION DEL USUARIO
def solicitar_opcion():

    try:
        usuario = int(input("\nSELECCIONA UNA OPCION: "))
        return usuario

    except ValueError:
        print("OPCION INVALIDA: DEBES INGRESAR UN NUMERO DEL 1 AL 4")
        return None


# FUNCION PARA MOSTRAR LAS ESTADISTICAS FINALES
def mostrar_estadisticas(estadisticas):

    total_partidas = (
        estadisticas["VICTORIAS"] +
        estadisticas["DERROTAS"] +
        estadisticas["EMPATES"]
    )

    print("\n===== ESTADISTICAS FINALES =====")
    print("VICTORIAS:", estadisticas["VICTORIAS"])
    print("DERROTAS:", estadisticas["DERROTAS"])
    print("EMPATES:", estadisticas["EMPATES"])
    print("TOTAL DE PARTIDAS:", total_partidas)


# FUNCION PARA MOSTRAR EL HISTORIAL DE PARTIDAS
def mostrar_historial(historial_partidas):

    print("\n===== HISTORIAL DE PARTIDAS =====")

    if len(historial_partidas) == 0:
        print("NO SE REGISTRARON PARTIDAS.")

    else:
        for numero, partida in enumerate(historial_partidas, start=1):

            print(
                numero, ". USUARIO:", partida["usuario"],
                "| COMPUTADORA:", partida["computadora"],
                "| RESULTADO:", partida["resultado"]
            )


# FUNCION PARA MOSTRAR EL MENSAJE DE DESPEDIDA
def mostrar_despedida():

    print("\n¡GRACIAS POR JUGAR CONMIGO!")
