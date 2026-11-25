# Definisati strukturu podataka za predstavljanje stanja igre.,Za svako polje potrebno je sačuvati boju
# i vlasnika (neutralno, P1 ili P2).matrica sa celim brojem od 2-15(boje) i 0 neutralno 1 igrac 1 2 igrac 2
import random

#from docutils.writers import null

igra=1    #ciji je potez 1 igrac 1, 2 igrac 2

#  Unos dimenzije table N (2-30) i broja K (2-15).
#  Implementirati unos početnih parametara igre.
def makeBoard(numColors=2, N=2):
    board = [[[random.randint(2,numColors) ,0]for i in range(N)] for j in range(N)]

    print(board)

    #board[0][0]  [0]  -boja
    #board[0][0]  [1] -vlasnik

    board[0][0][1]=1        #igrac 1
    board[N-1][N-1][1]=2    #igrac 2

    print(board)

    return board

# ili nema dozvoljen potez.
#  Vratiti samo boje kojima igrač na potezu osvaja bar jedno novo polje ili može da preuzme
# protivnički region.
def legalMoves(board):
    legalMoves = list()

    # igrac 1
    if igra == 1:
        for i in range(len(board)):           #kolona
            for j in range(len(board[i])):    #vrsta
                if board[i][j][1]==1:

                    # gore
                    if i > 0 and board[i-1][j][1]==0:
                        legalMoves.append((i-1, j))

                    # dole
                    if i < len(board)-1 and board[i+1][j][1]==0:
                        legalMoves.append((i+1, j))

                    # levo
                    if j > 0 and board[i][j-1][1]==0:
                        legalMoves.append((i, j-1))

                    # desno
                    if j < len(board[i])-1 and board[i][j+1][1]==0:
                        legalMoves.append((i, j+1))

    # igrac 2
    if igra == 2:
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j][1] == 2:

                    # gore
                    if i > 0 and board[i-1][j][1]==0:
                        legalMoves.append((i-1, j))

                    # dole
                    if i < len(board)-1 and board[i+1][j][1]==0:
                        legalMoves.append((i+1, j))

                    # levo
                    if j > 0 and board[i][j-1][1]==0:
                        legalMoves.append((i, j-1))

                    # desno
                    if j < len(board[i])-1 and board[i][j+1][1]==0:
                        legalMoves.append((i, j+1))

    return legalMoves
#Da li je jedan igrač preuzeo sva polja protivničkog regiona

def endOfGame(board):
    igrac1 = 0
    igrac2 = 0

    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j][1] == 1:
                igrac1 += 1

            elif board[i][j][1] == 2:
                igrac2 += 1

    if igrac1 == 0:
        return 2

    if igrac2 == 0:
        return 1

    legal = legalMoves(board)

    if len(legal) == 0:
        return 2 if igra == 1 else 1

    return 0         #ako niko ne pobedi vrati 0


#  Implementirati funkcije koje obezbeđuju prikaz proizvoljnog stanja problema (igre).
def displayBoard(board):
    for i in range(len(board)):
        for j in range(len(board[i])):

            boja = board[i][j][0]
            vlasnik = board[i][j][1]

            print(f"[{boja} {vlasnik}]", end=" ")

        print()



board = makeBoard(8, 5)
displayBoard(board)
print(endOfGame(board))
print(legalMoves(board))


#  Vratiti samo boje kojima igrač na potezu osvaja bar jedno novo polje ili može da preuzme
# protivnički region.
#  Omogućiti izbor koji igrač igra prvi (P1 ili P2).
#  Prikaz boje neutralnih polja, kao i boja regiona igrača, sa crnim ili belim tačkicama, koje označavaju
# pripadanje regionu igrača.
#  Realizovati funkcije za unos poteza.
#  Potez se sastoji od izbora boje.
#  Realizovati funkcije koje proveravaju da li je unos poteza ispravan.