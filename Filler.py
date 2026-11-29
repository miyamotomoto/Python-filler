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
def createGameState(board, numColors,N,currentPlayer = 1):
    return {
        "board":board,
        "N":N,    
        "numColors":numColors,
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

# ili nema dozvoljen potez.
#  Vratiti samo boje kojima igrač na potezu osvaja bar jedno novo polje ili može da preuzme
# protivnički region.
def legalMoves(board,cp):   #sad mora da se menja zbog state(stanja)
    legalMoves = list()

    #igra = state["currentPlayer"]
    igra = cp   #razlog zasto sam ovako je da moze kasnije da se zove za razlicita stanja

    # igrac 1
    if igra == 1:
        for i in range(len(board)):           #kolona
            for j in range(len(board[i])):    #vrsta
                if board[i][j][1]==1:               #treba da se doda and

                    color=board[i][j][0]
                    # gore
                    if i > 0 and board[i-1][j][1]==0 and board[i-1][j][0]!=color :
                        legalMoves.append((i-1, j))

                    # dole
                    if i < len(board)-1 and board[i+1][j][1]==0 and board[i+1][j][0]!=color :
                        legalMoves.append((i+1, j))

                    # levo
                    if j > 0 and board[i][j-1][1]==0 and board[i][j-1][0]!=color:
                        legalMoves.append((i, j-1))

                    # desno
                    if j < len(board[i])-1 and board[i][j+1][1]==0 and board[i][j+1][0]!=color:
                        legalMoves.append((i, j+1))

    # igrac 2
    if igra == 2:
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j][1] == 2:

                    color = board[i][j][0]
                    # gore
                    if i > 0 and board[i-1][j][1]==0 and board[i-1][j][0]!=color :
                        legalMoves.append((i-1, j))

                    # dole
                    if i < len(board)-1 and board[i+1][j][1]==0 and board[i+1][j][0]!=color :
                        legalMoves.append((i+1, j))

                    # levo
                    if j > 0 and board[i][j-1][1]==0 and board[i][j-1][0]!=color :
                        legalMoves.append((i, j-1))

                    # desno
                    if j < len(board[i])-1 and board[i][j+1][1]==0 and board[i][j+1][0]!=color :
                        legalMoves.append((i, j+1))

    return legalMoves
#Da li je jedan igrač preuzeo sva polja protivničkog regiona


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
def legalColors(state):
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
                    colors.add(color)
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

    if len(legalColors(state)) == 0:
        if count1 > count2:
            return 1
        elif count2 > count1:
            return 2
        return 3

    return 0




#  Implementirati funkcije koje obezbeđuju prikaz proizvoljnog stanja problema (igre).
def displayBoard(board):
    for i in range(len(board)):
        for j in range(len(board[i])):

            boja = board[i][j][0]
            vlasnik = board[i][j][1]

            print(f"[{boja} {vlasnik}]", end=" ")

        print()

board = makeBoard(8, 5)
state=createGameState(board,inputGameParameters())

displayBoard(board)
print(endOfGame(board))
print(legalMoves(board))



#  Omogućiti izbor koji igrač igra prvi (P1 ili P2).
#  Prikaz boje neutralnih polja, kao i boja regiona igrača, sa crnim ili belim tačkicama, koje označavaju
# pripadanje regionu igrača.
#  Realizovati funkcije za unos poteza.
#  Potez se sastoji od izbora boje.
#  Realizovati funkcije koje proveravaju da li je unos poteza ispravan.