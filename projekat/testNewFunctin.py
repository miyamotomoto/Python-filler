
from copy import deepcopy
from Filler import *


def testFunctions():

    print("\n========== TESTIRANJE ==========\n")

    # 1. Kreiranje pocetnog stanja
    N = 5
    K = 5

    board = makeBoard(N, K)
    state = createGameState(board, K, N, 1)

    print("1. POCETNA TABLA")
    displayBoard(state)

    # Cuvamo kopiju pocetnog stanja za kasnije provere
    originalBoard = deepcopy(state["board"])

    # 2. Inicijalno povezivanje igraca 1
    print("\n2. CONNECT BOARD - IGRAC 1")

    state["currentPlayer"] = 1
    result1 = connectBoard(state)

    print("Pobeda:", result1)
    displayBoard(state)

    # 3. Inicijalno povezivanje igraca 2
    print("\n3. CONNECT BOARD - IGRAC 2")

    state["currentPlayer"] = 2
    result2 = connectBoard(state)

    print("Pobeda:", result2)
    displayBoard(state)

    # 4. Vracamo potez igracu 1
    state["currentPlayer"] = 1

    # 5. Provera legalMoves
    print("\n4. LEGAL MOVES")

    legal = legalMoves(state)

    print("Dozvoljene boje:", legal)

    if not legal:
        print("Nema dostupnih poteza!")
        return

    # 6. Testiranje genState
    print("\n5. GEN STATE")

    color = legal[0]

    # Cuvamo stanje pre poziva genState
    boardBeforeGen = deepcopy(state["board"])

    newState = genState(state, color)

    print("Izabrana boja:", color)

    print("\nOriginalna tabla:")
    displayBoard(state)

    print("\nNova tabla:")
    displayBoard(newState)

    print("\nSledeci igrac:", newState["currentPlayer"])

    # Provera da li genState menja originalno stanje
    print(
        "Originalno stanje sacuvano:",
        state["board"] == boardBeforeGen
    )

    # 7. Testiranje gameStates
    print("\n6. GAME STATES")

    states = gameStates(state)

    print("Broj generisanih stanja:", len(states))

    for color, childState in states.items():

        print("\nIzabrana boja:", color)
        displayBoard(childState)

        print("Sledeci igrac:", childState["currentPlayer"])

    # Provera da li su sva generisana stanja nezavisna
    print(
        "\nOriginalno stanje nakon gameStates sacuvano:",
        state["board"] == boardBeforeGen
    )

    # 8. Testiranje connectBoard nakon poteza
    print("\n7. CONNECT BOARD - NOVI POTEZ")

    testState = deepcopy(state)

    chosenColor = legal[0]

    boardBeforeConnect = deepcopy(testState["board"])

    print("Pre poteza:")
    displayBoard(testState)

    winner = connectBoard(testState, chosenColor)

    print("\nIzabrana boja:", chosenColor)
    print("Da li je protivnik osvojen:", winner)

    print("\nPosle poteza:")
    displayBoard(testState)

    # Provera da li je connectBoard promenio tablu
    print(
        "\nTabla promenjena:",
        testState["board"] != boardBeforeConnect
    )

    # 9. TESTIRANJE HEURISTIKE

    print("\n8. TESTIRANJE HEURISTIKE")

    testState = deepcopy(state)

    print("\nPocetno stanje:")
    displayBoard(testState)

    print("Heuristika za igraca 1:", evaluation(testState, 1))
    print("Heuristika za igraca 2:", evaluation(testState, 2))

    # Testiramo sve moguce poteze
    states = gameStates(testState)

    for color, childState in states.items():

        print("\n--------------------------------")
        print("Izabrana boja:", color)
        print("Sledeci igrac:", childState["currentPlayer"])

        displayBoard(childState)

        print("Ocena za igraca 1:", evaluation(childState, 1))
        print("Ocena za igraca 2:", evaluation(childState, 2))

    print("\n========== KRAJ TESTIRANJA ==========")


if __name__ == "__main__":
    testFunctions()
