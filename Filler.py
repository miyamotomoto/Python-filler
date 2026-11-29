# Definisati strukturu podataka za predstavljanje stanja igre.,Za svako polje potrebno je sačuvati boju
# i vlasnika (neutralno, P1 ili P2).matrica sa celim brojem od 2-15(boje) i 0 neutralno 1 igrac 1 2 igrac 2
import random

igra=1    #ciji je potez 1 igrac 1, 2 igrac 2

#  Unos dimenzije table N (2-30) i broja K (2-15).
#  Implementirati unos početnih parametara igre.
def makeBoard(N, numColors):
    board = [[[random.randint(0,numColors-1) ,0]for i in range(N)] for j in range(N)]

    board[0][0][1]=1        #igrac 1 board[0][0]  [0]  -boja
    board[N-1][N-1][1]=2    #igrac 2 board[0][0]  [1] -vlasnik

    return board

#Evo predloga za izmenu tj "dodatak"
def createGameState(board, numColors,N,firstPlayer,currentPlayer = 1):
    return {
        "board":board,
        "N":N,    
        "numColors":numColors,
        "player":firstPlayer,
        "currentPlayer":currentPlayer    #1 ili 2
    }

#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# #ne kapiram sto ima 2 funkcije za pravljenje game statea moze u createGameState(makeBoard(N,NumColors))
# def createInitialState(N,numColors,firstPlayer=1):
#     board = makeBoard(N,numColors)
#     return createGameState(board,numColors,N,firstPlayer)
# #Do ovde je taj prvi predlog za dictionary
# #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#  Omogućiti izbor koji igrač igra prvi (P1 ili P2).
def inputGameParameters():
    while True:
        try:
            N = int(input("Unesite dimenziju table (od 2 do 30) "))
            if 2<=N<=30:
                break
            print("N mora biti izmedju 2 i 30!")
        except ValueError:
            print("Unos mora biti ceo broj!")

    while True:
        try:
            K = int(input("Unesite broj boja na tabli (od 2 do 15) "))
            if 2<=K<=15:
                break
            print("K mora biti izmedju 2 i 15!")
        except ValueError:
            print("Unos mora biti ceo broj!")

    while True:
        prvi = input("Odredite ko igra prvi: c=covek ili r=racunar ").strip().lower()
        if prvi in ("c","r"):
            break
        print("Unesite c ili r!")
    if prvi == "c":
        players = {1:"covek", 2:"racunar"}
    else:
        players = {1:"racunar",2:"covek"}

    while True:
        try:
            firstToPlay = int(input("Koji igrac zapocinje igru? (1=prvi igrac ili 2=drugi igrac) "))
            if firstToPlay in (1,2):
                break
            print("Unesite 1 ili 2!")
        except ValueError:
            print("Unos mora biti ceo broj!")

    return N,K,players,firstToPlay


#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#izmenjen legalMoves sa stanjima umesto igra globalnom
#ovo vraca boje umesto legalne pokrete za nekog igraca
def neighbors(i,j,N):
    if i > 0:
        yield (i-1,j)
    if i < N-1:
        yield (i+1,j)
    if j > 0:
        yield (i,j-1)
    if j< N-1:
        yield (i,j+1)

#  Vratiti samo boje kojima igrač na potezu osvaja bar jedno novo polje ili može da preuzme
# protivnički region.
def legalMoves(state):
    board = state["board"]
    N = state["N"]
    player = state["currentPlayer"]

    colors = set()

    for i in range(N):
        for j in range(N):
            if board[i][j][1] != player:
                continue
            for ni, nj in neighbors(i,j,N):
                color, owner = board[ni][nj]
                if owner != player:
                    colors.add(color)   #ovo je sa opccijom da ga pojede protivnik
    return sorted(colors)
#Do ovde je predlog nove legalMove funkcije sa stanjima
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


def endOfGame(state):
    board = state["board"]
    N = state["N"]

    count1 = 0
    count2 = 0

    for i in range(N):
        for j in range(N):
            owner = board[i][j][1]

            if owner == 1:
                count1 += 1
            elif owner == 2:
                count2 += 1

    if count1 == 0:
        return 2

    if count2 == 0:
        return 1

    if len(legalMoves(state)) == 0:
        if count1 > count2:
            return 1
        elif count2 > count1:
            return 2
        return 3

    return 0

#  Realizovati funkcije za unos poteza.
#  Potez se sastoji od izbora boje.
def inputMove(state):
    while True:
        legal = legalMoves(state)

        if len(legal) == 0:
            print("Nema dostupnih poteza!")
            return None

        print("Dozvoljene boje:", legal)

        try:
            color = int(input("Izaberite boju: "))

            if color in legal:
                return color

            print("Nedozvoljena boja! Pokusajte ponovo.")

        except ValueError:
            print("Morate uneti ceo broj!")


#  Implementirati funkcije koje obezbeđuju prikaz proizvoljnog stanja problema (igre).
def displayBoard(board):
    for i in range(len(board)):
        for j in range(len(board[i])):

            boja = board[i][j][0]
            vlasnik = board[i][j][1]

            if vlasnik == 0:
                tacka = " "
            elif vlasnik == 1:
                tacka = "○"
            else:
                tacka = "●"

            print(f"[{boja}{tacka}]", end=" ")

        print()


N, K, players, firstToPlay = inputGameParameters()     #players = {1:"covek", 2:"racunar"}
board = makeBoard(N, K)                                #firstToPlay 1 ili 2
state = createGameState(board,K,N, players,firstToPlay)

displayBoard(board)
print(endOfGame(state))
print(legalMoves(state))
inputMove(state)



#  Prikaz boje neutralnih polja, kao i boja regiona igrača, sa crnim ili belim tačkicama, koje označavaju
# pripadanje regionu igrača.


##OVO MI GPT NAPRAVIO


import tkinter as tk

# Boje koje odgovaraju brojevima u matrici
PALETTE = [
    "#E96B50",  # 0 - narandzasto-crvena
    "#F5C85B",  # 1 - zuta
    "#A5CC6B",  # 2 - zelena
    "#9271C2",  # 3 - ljubicasta
    "#F49B48",  # 4 - narandzasta
    "#43B5C2",  # 5 - tirkizna
    "#507BBE",  # 6 - plava
    "#D66AA5",  # 7 - roze
    "#B9A1D5",
    "#8CC7A0",
    "#D5A36B",
    "#A0A0A0",
    "#E5A0A0",
    "#80B8A0",
    "#777777"
]


def displayGUI(state):
    root = tk.Tk()
    root.title("Filler - igra")

    board = state["board"]
    N = state["N"]
    K = state["numColors"]

    cellSize = 45
    gap = 4
    margin = 10

    boardSize = N * (cellSize + gap) + margin * 2

    selectedColor = tk.IntVar(value=-1)

    # Naslov
    title = tk.Label(
        root,
        text="FILLER",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=10)

    # Canvas za tablu
    canvas = tk.Canvas(
        root,
        width=boardSize,
        height=boardSize,
        bg="#E8EDF3",
        highlightthickness=0
    )
    canvas.pack(padx=10, pady=10)

    def drawBoard():
        canvas.delete("all")

        for i in range(N):
            for j in range(N):

                color, owner = board[i][j]

                x1 = margin + j * (cellSize + gap)
                y1 = margin + i * (cellSize + gap)
                x2 = x1 + cellSize
                y2 = y1 + cellSize

                # Crtanje polja
                canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=PALETTE[color],
                    outline="white",
                    width=2
                )

                # Oznaka vlasnika
                if owner != 0:
                    radius = 13
                    cx = (x1 + x2) / 2
                    cy = (y1 + y2) / 2

                    if owner == 1:
                        fill = "black"
                        textColor = "white"
                        label = "P1"
                    else:
                        fill = "white"
                        textColor = "black"
                        label = "P2"

                    canvas.create_oval(
                        cx - radius, cy - radius,
                        cx + radius, cy + radius,
                        fill=fill,
                        outline="#555555",
                        width=2
                    )

                    canvas.create_text(
                        cx, cy,
                        text=label,
                        fill=textColor,
                        font=("Arial", 9, "bold")
                    )

    # Informacija o potezu
    playerLabel = tk.Label(
        root,
        text=f"Na potezu je igrac P{state['currentPlayer']}",
        font=("Arial", 13)
    )
    playerLabel.pack(pady=5)

    # Izbor boje
    colorLabel = tk.Label(
        root,
        text="Izaberite boju:",
        font=("Arial", 11)
    )
    colorLabel.pack(pady=5)

    paletteFrame = tk.Frame(root)
    paletteFrame.pack(pady=10)

    def chooseColor(color):
        legal = legalMoves(state)

        if color not in legal:
            colorLabel.config(
                text="Ta boja nije dozvoljena!",
                fg="red"
            )
            return

        selectedColor.set(color)

        colorLabel.config(
            text=f"Izabrana boja: {color}",
            fg="black"
        )

        print("Izabrana boja:", color)

    for color in range(K):
        button = tk.Button(
            paletteFrame,
            bg=PALETTE[color],
            width=4,
            height=2,
            relief="raised",
            command=lambda c=color: chooseColor(c)
        )
        button.grid(row=0, column=color, padx=3)

    drawBoard()

    root.mainloop()


displayGUI(state)