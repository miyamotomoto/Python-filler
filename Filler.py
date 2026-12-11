import random
import tkinter as tk
from copy import deepcopy
import SearchTree as ST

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




def makeBoard(N, numColors):
    board = [[[random.randint(0,numColors-1) ,0]for _ in range(N)] for _ in range(N)]

    board[0][0][1]=1        #igrac 1 board[0][0]  [0]  -boja
    board[N-1][N-1][1]=2    #igrac 2 board[0][0]  [1] -vlasnik

    return board

def createGameState(board, numColors,N,currentPlayer = 1):
    return {
        "board":board,
        "N":N,    
        "numColors":numColors,
        "currentPlayer":currentPlayer    #1 ili 2
    }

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

def neighbors(i,j,N):
    if i > 0:
        yield (i-1,j)
    if i < N-1:
        yield (i+1,j)
    if j > 0:
        yield (i,j-1)
    if j< N-1:
        yield (i,j+1)

def legalMoves(state):
    board = state["board"]
    N = state["N"]
    player = state["currentPlayer"]
    opponent = 2 if player == 1 else 1

    own_color=-1
    for i in range(N):
        for j in range(N):
            if board[i][j][1] == player:
                own_color=board[i][j][0]
                break
        if own_color!=-1:
            break

    candidate_colors = set()

    for i in range(N):
        for j in range(N):
            if board[i][j][1] != player:
                continue
            for ni, nj in neighbors(i, j, N):
                color, owner = board[ni][nj]
                if owner == opponent:
                    continue
                elif owner == 0 and color != own_color:
                    candidate_colors.add(color)

    return sorted(candidate_colors)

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

#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#OD OVDE JE NOVO
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# Odrediti sve dozvoljene boje i formirati sva moguća naredna stanja.


def genState(state, color=-1):
    board = deepcopy(state["board"])
    N = state["N"]
    player = state["currentPlayer"]
    numColors = state["numColors"]
    opponent = 2 if player == 1 else 1
    end = -1

    if (color <= numColors and color >= 0):

        for i in range(N):
            for j in range(N):
                if board[i][j][1] == player:
                    board[i][j][0] = color      # sve njegove boje postavlja na novu
                                                # i ne menja vlasnika jer su vec njegove
        while end != 1:
            end = 1
            for i in range(N):
                for j in range(N):
                    if board[i][j][1] != player:
                        continue
                    for ni, nj in neighbors(i, j, N):
                        color_cell, owner = board[ni][nj]
                        if (
                                color_cell == color and owner != player):  # ako komsijska celija = novoizabranoj onda
                            board[ni][nj][1] = player
                            end = -1
    resultState = createGameState(board,numColors,N,opponent)

    return resultState


def gameStates(state):
    candidate_colors = legalMoves(state)

    states = {}

    for color in candidate_colors:
        states[color] = genState(state,color)

    return states


#
# Napisati funkciju koja menja stanje igre nakon izbora boje.
#  Pri promeni stanja osvojiti sva povezana neutralna polja izabrane boje i
# promeniti boju svih polja regiona igrača.
#  Ako se regioni dodiruju i izabrana je trenutna boja protivničkog regiona,
# preuzeti polja protivnika i proglasiti pobednika


def connectBoard(state,color=-1):          #kada je -1 tad je za inicijalnu tabelu
    board = state["board"]
    N=state["N"]
    player=state["currentPlayer"]
    numColors=state["numColors"]
    opponent = 2 if player == 1 else 1
    end=-1
    endOfGame=False

    own_color=-1

    if(color == -1):                                  #ako nema boja onda je samo za pocetak igre
        for i in range(N):                            #treba za oba igraca odma na pocetku pre pocetka igre
            for j in range(N):
                if board[i][j][1] == player:
                    own_color = board[i][j][0]
                    break
            if own_color != -1:                       #nalazi svoju boju
                break

        while end !=1:
            end=1
            for i in range(N):
                for j in range(N):
                    if board[i][j][1] != player:
                        continue
                    for ni, nj in neighbors(i, j, N):                #sa svaku boju koja je komsija postojece se proveri
                        color_cell, owner = board[ni][nj]

                        if(color_cell==own_color and owner != player):
                            if owner == opponent:                       #ako osvoji i protivnicko onda je pobedio
                                endOfGame=True
                            board[ni][nj][1]=player                     #boja se ne menja jer je ==sopstvenoj
                            end=-1
    elif(color <= numColors and color >=0):
        state["currentPlayer"]=opponent
        for i in range(N):
            for j in range(N):
                if board[i][j][1] == player:
                    board[i][j][0]=color           #sve njegove boje postavlja na novu
                                                   #i ne menja vlasnika jer su vec njegove
        while end !=1:
            end=1
            for i in range(N):
                for j in range(N):
                    if board[i][j][1] != player:
                        continue
                    for ni, nj in neighbors(i, j, N):
                         color_cell, owner = board[ni][nj]
                         if(color_cell==color and owner != player):   #ako komsijska celija = novoizabranoj onda
                             if owner == opponent:
                                 endOfGame=True
                             board[ni][nj][1]=player
                             end=-1
    state["board"]=board

    return endOfGame


def evaluation(state, winner):
    N = state["N"]
    turn = state["currentPlayer"]
    board = state["board"]

    half = N * N / 2
    loser = 1 if winner == 2 else 2
    win = 100000

    countW = 0
    countL = 0

    colorW = -1
    colorL = -1

    colorOptW = set()
    colorOptL = set()

    setW = set()
    setL = set()

    # Broj polja i trenutne boje igraca
    for i in range(N):
        for j in range(N):
            if board[i][j][1] == winner:
                countW += 1
                colorW = board[i][j][0]

            elif board[i][j][1] == loser:
                countL += 1
                colorL = board[i][j][0]

    # Okolna polja oba igraca
    touching = False

    for i in range(N):
        for j in range(N):

            if board[i][j][1] == winner:
                for ni, nj in neighbors(i, j, N):
                    color, owner = board[ni][nj]

                    if owner == loser:
                        touching = True
                    elif owner == 0:
                        setW.add((ni, nj))

            elif board[i][j][1] == loser:
                for ni, nj in neighbors(i, j, N):
                    color, owner = board[ni][nj]

                    if owner == 0:
                        setL.add((ni, nj))

    # Moguce boje za svakog igraca
    for i, j in setW:
        color, owner = board[i][j]

        if color != colorW:
            colorOptW.add(color)

    for i, j in setL:
        color, owner = board[i][j]

        if color != colorL:
            colorOptL.add(color)

    # TERMINALNI CVOROVI

    if countL == 0:
        return win

    if countW == 0:
        return -win

    if turn == winner and not colorOptW:
        return win if countW > countL else -win

    if turn == loser and not colorOptL:
        return win if countW > countL else -win

    if touching:
        if turn == winner and colorL in colorOptW:
            return win

        if turn == loser and colorW in colorOptL:
            return -win

    # NE-TERMINALNI CVOROVI

    # Broj polja koja igrac moze odmah da osvoji
    gainW = set()
    gainL = set()

    for c in colorOptW:
        gained = set()

        for i, j in setW:
            if board[i][j][1] == 0 and board[i][j][0] == c:
                gained.add((i, j))

        gainW.add((c, len(gained)))

    for c in colorOptL:
        gained = set()

        for i, j in setL:
            if board[i][j][1] == 0 and board[i][j][0] == c:
                gained.add((i, j))

        gainL.add((c, len(gained)))

    # Najveci moguci dobitak
    bestW = max((gain for color, gain in gainW), default=0)
    bestL = max((gain for color, gain in gainL), default=0)

    # Broj mogucih boja
    optionsW = len(colorOptW)
    optionsL = len(colorOptL)

    # Trenutna vecina
    majority = 0

    if countW > half:
        majority = 1000
    elif countL > half:
        majority = -1000

    # Vecina nakon najboljeg moguceg poteza
    majority_leser = 0

    if turn == winner and countW + bestW > half:
        majority_leser = 500

    if turn == loser and countL + bestL > half:
        majority_leser = -500

    return (
        10 * (countW - countL)
        + 5 * (bestW - bestL)
        + 3 * (optionsW - optionsL) * (1 if turn == winner else -1)
        + majority
        + majority_leser
    )
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#DO OVDE JE NOVO
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

def inputMove(state):
        legal = legalMoves(state)

        if len(legal) == 0:
            print("Nema dostupnih poteza!")
            #endOfGame(state)                #i nesto da izadje
            return None
        while True:
            print("Dozvoljene boje:", legal)

            try:
                color = int(input("Izaberite boju: "))

                if color in legal:
                    return color

                print("Nedozvoljena boja! Pokusajte ponovo.")

            except ValueError:
                print("Morate uneti ceo broj!")

def displayBoard(state):
    board = state["board"]

    #connectBoard(state)   ovo je ono za 2 deo

    for i in range(state["N"]):
        for color, owner in board[i]:
            if owner == 0:
                tacka = " "
            elif owner == 1:
                tacka = "●"
            else:
                tacka = "○"

            print(f"[{color}{tacka}]", end=" ")

        print()

def displayGUI(state):
    root = tk.Tk()
    root.title("Borba za teritoriju - igra")

    board = state["board"]
    N = state["N"]
    K = state["numColors"]
    legal = legalMoves(state)

    screenH = root.winfo_screenheight()
    screenW = root.winfo_screenwidth()
    availableH = max(220, int(screenH * 0.62))
    availableW = max(220, int(screenW * 0.85))
    maxBoardPx = min(availableH, availableW, 700)

    gap = 2 if N >= 18 else 4
    margin = 10
    cellSize = max(10, (maxBoardPx - margin * 2 - gap * (N - 1)) // N)
    boardSize = N * cellSize + (N - 1) * gap + margin * 2

    title = tk.Label(
        root,
        text="Borba za teritoriju",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=10)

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

                canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=PALETTE[color],
                    outline="white",
                    width=2
                )

                if owner != 0:
                    radius = cellSize * 0.28
                    cx = (x1 + x2) / 2
                    cy = (y1 + y2) / 2

                    dotFill = "black" if owner == 1 else "white"
                    dotOutline = "#222222" if owner == 2 else "black"

                    canvas.create_oval(
                        cx - radius, cy - radius,
                        cx + radius, cy + radius,
                        fill=dotFill,
                        outline="#555555",
                        width=2
                    )

                    if cellSize >= 28 and ((i == 0 and j == 0) or (i == N - 1 and j == N - 1)):
                        label = "P1" if owner == 1 else "P2"
                        textColor = "white" if owner == 1 else "black"
                        canvas.create_text(
                            cx, cy,
                            text=label,
                            fill=textColor,
                            font=("Arial", 8, "bold")
                        )

    playerLabel = tk.Label(
        root,
        text=f"Na potezu je igrac P{state['currentPlayer']}",
        font=("Arial", 13)
    )
    playerLabel.pack(pady=5)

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

        colorLabel.config(
            text=f"Izabrana boja: {color}",
            fg="black"
        )

        print("Izabrana boja:", color)

    swatchSize = 34 if K <= 10 else 26
    pad = 4 if K <= 10 else 2

    for color in range(K):
        allowed = color in legal
        swatch = tk.Canvas(
            paletteFrame,
            width=swatchSize,
            height=swatchSize,
            bg=PALETTE[color],
            highlightthickness=1,
            highlightbackground="#444444" if allowed else "#999999",
            cursor="hand2" if allowed else "arrow"
        )

        if not allowed:
            m = max(5, swatchSize // 5)
            swatch.create_line(
                m, m, swatchSize - m, swatchSize - m,
                fill="#222222", width=2
            )
            swatch.create_line(
                swatchSize - m, m, m, swatchSize - m,
                fill="#222222", width=2
            )

        swatch.bind("<Button-1>", lambda e, c=color: chooseColor(c))
        swatch.grid(row=0, column=color, padx=pad)

    drawBoard()
    root.mainloop()

if __name__ == "__main__":
    N, K, players, firstToPlay = inputGameParameters()    # players = {1:"covek", 2:"racunar"}
    board = makeBoard(N, K)
    state = createGameState(board, K, N, firstToPlay)     # firstToPlay: 1 ili 2

    displayGUI(state)
    #displayBoard(state)