import random
import tkinter as tk
from copy import deepcopy
import SearchTree as ST
import json
import re

HEX_PATTERN = re.compile(r"^#[0-9A-Fa-f]{6}$")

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
                    board[i][j][0]=color            #sve njegove boje postavlja na novu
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


def evaluation(state,winner):
    N = state["N"]  # 2-30
    turn = state["currentPlayer"]
    board = state["board"]

    turn=state["currentPlayer"]
    half=N*N/2
    touching=False
    loser= 1 if winner==2 else 2
    win=100000

    #broj polja koja poseduje svaki
    countW=0
    countL=0

    #trenutna boja za w i l
    colorW=-1
    colorL=-1

    #koje boje moze da bira w koje l
    colorOptW=set()            #ako je na potezu 1 onda su njegove boje sigurne pa se vise cene???
    colorOptL=set()

    #Okolna polja
    setW=set()
    setL=set()

    for i in range(N):
        for j in range(N):                          #odredjuje samo kolko polja je ko zauzeo i boju
            if board[i][j][1]==winner:
                countW+=1
                colorW=board[i][j][0]
            elif board[i][j][1]==loser:
                countL+=1
                colorL=board[i][j][0]

    for i in range(N):
        for j in range(N):
            if board[i][j][1] == winner:
                continue
            for ni, nj in neighbors(i, j, N):
                color_cell, owner = board[ni][nj]
            if (owner == loser):
                touching = True
            elif owner == 0:
                setW.add((ni,nj))

    for i in range(N):
        for j in range(N):
            if board[i][j][1] == loser:
                continue
            for ni, nj in neighbors(i, j, N):
                color_cell, owner = board[ni][nj]
                if(owner==0):
                    setL.add((ni,nj))


    for i, j in setW:
        color, owner = board[i][j]
        if  color != colorW:
            colorOptW.add(color)

    for i, j in setL:
        color, owner = board[i][j]
        if  color != colorL:
            colorOptL.add(color)

    #TERMINALNI CVOR

    if countL==0:
        return win
    if countW==0:
        return -win

    if (turn==winner and  not colorOptW ):
            return win*(countW-countL)
    if (turn==loser and not colorOptL):
        return win*(countW-countL)

    if touching:           #ako se dodiruju i igrac na stanju u legalnim pokretima ima protivnicku boju
        if(turn==winner and colorOptW in colorL):
            return win
        if(turn==loser and colorOptL in colorW):
            return -win

        #treba posle da obradi ovaj slucaj mozda sm nznm jos kk

    # NEEETERMINALNI CVOR


    if turn==winner:
        colorOptW=legalMoves(state)
    elif turn==loser:
        colorOptL=legalMoves(state)

    #broj polja koje mogu da popune izborom boja
    gainW=set()            #sad ce bude (boja,br_preuzetih_polja)
    gainL=set()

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

        majority = 0
        if countW > half:
            majority = 1000
        elif countL > half:
            majority = -1000

        #ako odigra potez da ce ima vise
        majority_leser=0
        if(turn==winner and countW+max(gainW) > half):
                majority_leser= 500
        if turn==loser and countL+max(gainL)> half :
            majority_leser = -500

    bestW = max(gain for color, gain in gainW)
    bestL = max(gain for color, gain in gainL)

    optionsW = len(colorOptW)
    optionsL = len(colorOptL)
    #ovde imam listu boja i kolko uzima
    #ciji je potez
    #ko ima preko pola
    #ko ima vise sa odigranim

    return (
            10 * (countW - countL)                                          #broj zauzetih
            + 5 * (bestW - bestL)                                           #maks sto moze da uzme
            + 3 * (optionsW - optionsL) * (1 if turn == winner else -1)     #razlika u opcijama
            + majority                                                      #ko ima vecinu polja u smislu preko pola tabele zauzeto ako nema poteza to je pobeda
            + majority_leser                                                #u sledecem koraku kad bi izabrao najoblju boju
    )

#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#DO OVDE JE NOVO
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#JSON
def isStrictInt(val):
    return isinstance(val,int) and not isinstance(val,bool)

def saveGameState(state, filename="game_state.json", palette=None):
    if palette is None:
        palette = PALETTE
    numColors = state["numColors"]
    data = {
        "palette": {str(i):palette[i] for i in range(numColors)},
        "N": state["N"],
        "numColors": numColors,
        "board": state["board"],
        "current_player": state["currentPlayer"],
    }

    try:
        palette_json = json.dumps(data["palette"], indent=2, ensure_ascii=False).replace("\n", "\n  ")
        board_rows = [
            "    [" + ", ".join(f"[{cell[0]}, {cell[1]}]" for cell in row) + "]"
            for row in data["board"]
        ]
        board_json = "[\n" + ",\n".join(board_rows) + "\n  ]"

        formatted = (
            "{\n"
            f'  "palette": {palette_json},\n'
            f'  "N": {data["N"]},\n'
            f'  "numColors": {data["numColors"]},\n'
            f'  "board": {board_json},\n'
            f'  "current_player": {data["current_player"]}\n'
            "}"
        )

        with open(filename, "w", encoding="utf-8") as f:
            f.write(formatted)
        print("Stanje igre je sacuvano u: ", filename)
        return True
    except (OSError, TypeError) as err:
        print("Greska pri cuvanju stanja igre:", err)
        return False

def loadGameState(filename="game_state.json",palette=None):
    if palette is None:
        palette = PALETTE

    try: 
        with open(filename,"r",encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as err:
        print("Greska pri ucitavanju JSON fajla:",err)
        return None
    
    if not isinstance(data,dict):
        print("Neispravan format JSON fajla!")
        return None
    if "board" not in data or "current_player" not in data:
        print("Nedostaju obavezna polja u JSON fajlu!")
        return None
    currentPlayer = data["current_player"]
    if not isStrictInt(currentPlayer) or currentPlayer not in (1,2):
        print("Neispravna vrednost za current_player!")
        return None
    board = data["board"]
    if not isinstance(board,list) or len(board)==0:
        print("Neispravna matrica table!")
        return None
    N = len(board)
    if "N" in data and (not isStrictInt(data["N"]) or data["N"]!=N):
        print("Dimenzija N se ne poklapa sa tablom!")
        return None
    if not (2 <= N <= 30):
        print("Dimenzija N mora biti izmedju 2 i 30!")
        return None
    maxColor = -1
    for row in board:
        if not isinstance(row, list) or len(row) != N:
            print("Neispravan red na tabli!")
            return None
        for cell in row:
            if not isinstance(cell, list) or len(cell) != 2:
                print("Svako polje mora imati [boja, vlasnik]!")
                return None
            color, owner = cell
            if not (isStrictInt(color) and isStrictInt(owner)):
                print("Boja i vlasnik moraju biti celi brojevi!")
                return None
            if owner not in (0, 1, 2):
                print("Vlasnik polja mora biti 0, 1 ili 2!")
                return None
            if color < 0 or color >= 15:
                print("Indeks boje mora biti izmedju 0 i 14!")
                return None
            if color > maxColor:
                maxColor = color
    if "numColors" in data:
        K = data["numColors"]
        if not isStrictInt(K) or not (2 <= K <= 15):
            print("Neispravan broj boja K!")
            return None
    elif "palette" in data and isinstance(data["palette"], dict):
        K = len(data["palette"])
        if not (2 <= K <= 15):
            print("Neispravan broj boja u paleti!")
            return None
    else:
        K = max(2, maxColor + 1)

    if maxColor >= K:
        print("Na tabli postoji boja van opsega K!")
        return None

    if "palette" in data:
        jsonPalette = data["palette"]
        if not isinstance(jsonPalette, dict) or len(jsonPalette) < K:
            print("Paleta u JSON fajlu je nepotpuna!")
            return None
        for idx in range(K):
            key = str(idx)
            if key not in jsonPalette or not isinstance(jsonPalette[key], str) or not HEX_PATTERN.match(jsonPalette[key]):
                print("Neispravan HEX kod boje u paleti:", key)
                return None

    cleanBoard = [[[int(cell[0]), int(cell[1])] for cell in row] for row in board]
    return createGameState(cleanBoard, K, N, int(currentPlayer))
#KRAJ JSON

#COVEK VS COVEK
def isValidMove(state, color):
    return color in legalMoves(state)


def printWinner(state, result):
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

    print(f"\nRezultat polja — Igrač P1: {count1}, Igrač P2: {count2}")
    if result == 1:
        print("Kraj igre! Pobedio je igrač P1.")
    elif result == 2:
        print("Kraj igre! Pobedio je igrač P2.")
    elif result == 3:
        print("Kraj igre! Nerešeno.")


def covekVScovek(state=None, N=None, K=None, firstToPlay=1, filename="game_state.json"):
    if state is None:
        if N is None or K is None:
            N, K, _, firstToPlay = inputGameParameters()
        board = makeBoard(N, K)
        state = createGameState(board, K, N, firstToPlay)
        connectBoard(state)

    print("\n--- Partija: Čovek vs. Čovek ---")
    print("Komande: unesi broj boje za potez, 's' za čuvanje u JSON, 'l' za učitavanje iz JSON-a.")

    while True:
        displayBoard(state)
        status = endOfGame(state)
        if status != 0:
            printWinner(state, status)
            break

        player = state["currentPlayer"]
        legal = legalMoves(state)

        if len(legal) == 0:
            status = endOfGame(state)
            printWinner(state, status if status != 0 else 3)
            break

        print(f"\nNa potezu je igrač P{player}. Dozvoljene boje: {legal}")

        while True:
            unos = input("Izaberite boju (ili 's' / 'l'): ").strip().lower()

            if unos == "s":
                saveGameState(state, filename)
                continue

            if unos == "l":
                loaded = loadGameState(filename)
                if loaded is not None:
                    state = loaded
                    print("Nastavljate učitanu partiju.")
                    break
                continue

            try:
                color = int(unos)
            except ValueError:
                print("Neispravan unos! Unesite ceo broj boje, 's' ili 'l'.")
                continue

            if not isValidMove(state, color):
                print("Nedozvoljena boja! Pokušajte ponovo.")
                continue

            connectBoard(state, color)
            break

    return state
#KRAJ COVEK VS COVEK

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

def displayGUI(state, filename="game_state.json"):
    root = tk.Tk()
    root.title("Borba za teritoriju - igra")

    currentState = state
    board = currentState["board"]
    N = currentState["N"]
    K = currentState["numColors"]
    gameOver = False

    screenH = root.winfo_screenheight()
    screenW = root.winfo_screenwidth()
    availableH = max(220, int(screenH * 0.56))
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
    title.pack(pady=8)

    scoreLabel = tk.Label(
        root,
        text="",
        font=("Arial", 11, "bold")
    )
    scoreLabel.pack(pady=2)

    canvas = tk.Canvas(
        root,
        width=boardSize,
        height=boardSize,
        bg="#E8EDF3",
        highlightthickness=0
    )
    canvas.pack(padx=10, pady=8)

    playerLabel = tk.Label(
        root,
        text="",
        font=("Arial", 13)
    )
    playerLabel.pack(pady=4)

    colorLabel = tk.Label(
        root,
        text="Izaberite boju:",
        font=("Arial", 11)
    )
    colorLabel.pack(pady=4)

    paletteFrame = tk.Frame(root)
    paletteFrame.pack(pady=8)

    def updateScore():
        c1 = 0
        c2 = 0
        for i in range(N):
            for j in range(N):
                owner = board[i][j][1]
                if owner == 1:
                    c1 += 1
                elif owner == 2:
                    c2 += 1
        scoreLabel.config(text=f"Region P1: {c1}   |   Region P2: {c2}")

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

        updateScore()

    def refreshPalette():
        for widget in paletteFrame.winfo_children():
            widget.destroy()

        legal = [] if gameOver else legalMoves(currentState)
        swatchSize = 34 if K <= 10 else 26
        pad = 4 if K <= 10 else 2

        for c in range(K):
            allowed = (not gameOver) and (c in legal)
            swatch = tk.Canvas(
                paletteFrame,
                width=swatchSize,
                height=swatchSize,
                bg=PALETTE[c],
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

            if allowed:
                swatch.bind("<Button-1>", lambda e, col=c: chooseColor(col))
            swatch.grid(row=0, column=c, padx=pad)

    def checkGameStatus():
        nonlocal gameOver
        status = endOfGame(currentState)
        if status == 1:
            gameOver = True
            playerLabel.config(text="Kraj igre! Pobedio je igrac P1.", fg="green")
            colorLabel.config(text="Partija je zavrsena.", fg="black")
            return True
        elif status == 2:
            gameOver = True
            playerLabel.config(text="Kraj igre! Pobedio je igrac P2.", fg="green")
            colorLabel.config(text="Partija je zavrsena.", fg="black")
            return True
        elif status == 3:
            gameOver = True
            playerLabel.config(text="Kraj igre! Nereseno.", fg="green")
            colorLabel.config(text="Partija je zavrsena.", fg="black")
            return True

        playerLabel.config(
            text=f"Na potezu je igrac P{currentState['currentPlayer']}",
            fg="black"
        )
        return False

    def chooseColor(color):
        if gameOver:
            return

        legal = legalMoves(currentState)
        if color not in legal:
            colorLabel.config(
                text="Ta boja nije dozvoljena!",
                fg="red"
            )
            return

        connectBoard(currentState, color)
        drawBoard()
        finished = checkGameStatus()
        refreshPalette()

        if not finished:
            colorLabel.config(
                text=f"Izabrana boja: {color}",
                fg="black"
            )

    def handleSave():
        if saveGameState(currentState, filename):
            colorLabel.config(text=f"Sacuvano u {filename}", fg="blue")
        else:
            colorLabel.config(text="Greska pri cuvanju!", fg="red")

    def handleLoad():
        nonlocal currentState, board, N, K, gameOver
        loaded = loadGameState(filename)
        if loaded is None:
            colorLabel.config(text="Greska pri ucitavanju JSON-a!", fg="red")
            return

        currentState = loaded
        board = currentState["board"]
        N = currentState["N"]
        K = currentState["numColors"]
        gameOver = False

        drawBoard()
        refreshPalette()
        if not checkGameStatus():
            colorLabel.config(text=f"Ucitano iz {filename}", fg="blue")

    btnFrame = tk.Frame(root)
    btnFrame.pack(pady=6)

    tk.Button(btnFrame, text="Sacuvaj JSON", command=handleSave).pack(side="left", padx=5)
    tk.Button(btnFrame, text="Ucitaj JSON", command=handleLoad).pack(side="left", padx=5)

    drawBoard()
    refreshPalette()
    checkGameStatus()
    root.mainloop()

if __name__ == "__main__":
    N, K, players, firstToPlay = inputGameParameters()    # players = {1:"covek", 2:"racunar"}
    board = makeBoard(N, K)
    state = createGameState(board, K, N, firstToPlay)     # firstToPlay: 1 ili 2

    connectBoard(state)
    displayGUI(state)
    #covekVScovek(state)
