import random


from clases.enemigo import Enemigo
from clases.jugador import Jugador


def main():
    nombre_jugador = input(
        "bienvenido a la aventura en el espacio! por favor, ingresa tu nombre: "
    )
    jugador = Jugador(nombre_jugador)


    enemigos = [
        Enemigo("Alien", 50, 10),
        Enemigo("robot", 30, 5),
        Enemigo("monstruo", 70, 15),
    ]

    enemigos_derrotados = []

    print("comienza la aventura")

    while enemigos:
        enemigo_actual = random.choice(enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue

        print(f"Te encuentras con un {enemigo_actual.nombre} en tu camino")

        while enemigo_actual.salud > 0:
            accion = input("que deseas hacer? (atacar/huir): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(
                    f"has atacado al {enemigo_actual.nombre} y le has causado {dano_jugador} de daño"
                )
                enemigo_actual.recibir_dano(dano_jugador)

                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print(
                        f"el {enemigo_actual.nombre} te ataco y te causp {dano_enemigo} de daño"
                    )
                    jugador.recibir_dano(dano_enemigo)

                elif accion == "huir":
                    print("has decidido huir del combate")
                    break

        if jugador.salud <= 0:
            print("has perdido la partida")
            break
        if enemigo_actual.salud <= 0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove(enemigo_actual)

        jugador.ganar_experiencia(20)

        continuar = input("quieres seguir explorando (s/n) ").lower()

        if continuar != "s":
            print("gracias por haber jugado")
            break
    if not enemigos:
        print("felicidades has derrotados a todos los enemigos")

if __name__ == "__main__": #nos asegura que solo podemos ejecutar este scrupt desde el programa principal
    main()
