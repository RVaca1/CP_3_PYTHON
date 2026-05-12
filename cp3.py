temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]


def mostrar_salas(temp):

    num_sala = 0

    sala_mais_critica = 0

    n_sala_mais_critica = 0

    for sala in temp:
        num_sala += 1
        soma = 0
        registros_criticos = 0


        for temperatura in sala:
            soma += temperatura

            if temperatura >= 33:
                registros_criticos += 1


        if registros_criticos > sala_mais_critica:
            sala_mais_critica = registros_criticos
            n_sala_mais_critica = num_sala

        media = soma / len(sala)
        print(f"Sala {num_sala}")
        print(f"media: {media}")
        print(f"registros criticos: {registros_criticos}\n")
    print(f"Sala com mais risco: Sala {n_sala_mais_critica}")


mostrar_salas(temperaturas)

