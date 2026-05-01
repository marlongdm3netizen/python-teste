reserva = [
    [ ['0'], ['0'], ['0'], ['0'], ['0'] ],
    [ ['0'], ['0'], ['0'], ['0'], ['0'] ],
    [ ['0'], ['0'], ['0'], ['0'], ['0'] ],
    [ ['0'], ['0'], ['0'], ['0'], ['0'] ],
    [ ['0'], ['0'], ['0'], ['0'], ['0'] ]
]

while True:
    print()
    print("***Bem vindo ao Gerenciador de Cinema***")
    print()

    print("digite 1 para Fazer reserva")
    print("digite 2 para Cancelar reserva")
    print("digete 3 para Mostrar estado das cadeiras")
    print("digete 0 para Sair")

    opcao = input("digite uma opção:")

    match opcao:
        case '1':
            fila = int(input("Digite a fila 0 a 4:"))
            cadeiras = int(input("Digite a cadeira 0 a 4:"))
            if fila >= 0:
                if fila <= 4:
                    if cadeiras >= 0:
                        if cadeiras <= 4:
                            if reserva[fila][cadeiras][0] == '0':
                                reserva[fila][cadeiras][0] = 'X'
                                print("Reserva feita com sucesso.")
                            else:
                                print("Lugar já está ocupado.")

        case '2':
            fila = int(input("Digite a fila (0 a 4):"))
            cadeiras = int(input("Digite a coluna (0 a 4):"))
            if fila >= 0:
                if fila <= 4:
                    if cadeiras >= 0:
                        if cadeiras <= 4:
                            if reserva[fila][cadeiras][0] == 'X':
                                reserva[fila][cadeiras][0] = '0'
                                print("Reserva cancelada com sucesso.")
                            else:
                                print("Lugar já está livre.")

        case '3':
            print()
            print("Estado atual das cadeiras:")
            print()
            print("0 = Livre X = Ocupado")
            print()
            print("Fila 0:", reserva[0][0], reserva[0][1], reserva[0][2], reserva[0][3], reserva[0][4])
            print("Fila 1:", reserva[1][0], reserva[1][1], reserva[1][2], reserva[1][3], reserva[1][4])
            print("Fila 2:", reserva[2][0], reserva[2][1], reserva[2][2], reserva[2][3], reserva[2][4])
            print("Fila 3:", reserva[3][0], reserva[3][1], reserva[3][2], reserva[3][3], reserva[3][4])
            print("Fila 4:", reserva[4][0], reserva[4][1], reserva[4][2], reserva[4][3], reserva[4][4])

        case '0':
            print("Saindo do cinema")
            break

        case _:
            print("resposta inválida")
            print("digite de novo")