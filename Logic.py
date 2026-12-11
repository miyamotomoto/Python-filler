from pip._internal.models import candidate

from Filler import *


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
                        if (color_cell == color and owner != player):  # ako komsijska celija = novoizabranoj onda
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

def pseudoHeuristic(state,ourplayer):
    N=state["N"]                            #2-30
    turn=state["currentPlayer"]
    board=state["board"]
    rateing=-1000               #odlucio sam da ce bude -1000 do 1000


    loser=2 if ourplayer == 1 else 1
    numOfTiles=N*N
    doTheyTouch=False


    numForWinner=0
    numForLoser=0

    loserColor=-1
    winnerColor=-1

    colors=legalMoves(state)


    for i in range(N):
        for j in range(N):                          #odredjuje samo kolko polja je ko zauzeo
            if board[i][j][1]==ourplayer:
                numForWinner+=1
                winnerColor=board[i][j][0]
            elif board[i][j][1]==loser:
                numForLoser+=1
                loserColor=board[i][j][0]

    for i in range(N):
        for j in range(N):
            if board[i][j][1] != loser:
                continue
            for ni, nj in neighbors(i, j, N):
                color_cell, owner = board[ni][nj]
            if(owner == loser):
                doTheyTouch=True
                break
        if(doTheyTouch):break


    if(numForWinner>numOfTiles/2):
        if(doTheyTouch==False):
            return 800
        if(doTheyTouch==True):
            if turn==ourplayer and loserColor in colors:
                return 1000
            if turn==loser and winnerColor in colors:
                return -1000

    if(numForWinner<numOfTiles/2 and numForLoser>numOfTiles/2):
        if (doTheyTouch == False):
            return numForWinner-numForLoser
        if (doTheyTouch == True):
            if turn == ourplayer and loserColor in colors:
                return 1000
            if turn == loser and winnerColor in colors:
                return -1000

    if(numForWinner>numOfTiles/2):
        if (doTheyTouch == False):
            return numForWinner-numForLoser
        if (doTheyTouch == True):
            if turn == ourplayer and loserColor in colors:
                return 1000
            if turn == loser and winnerColor in colors:
                return -1000


    #1 ima vise ali moze protivnik da ga pojede
    #2 ima manje al moze protivnika da pojede
    #3 ima manje al ne moze protivnik da ga pojede
    #4 ima vise i ne moze protivnik da ga pojede

    #good:
    #osvaja puno polja(+ako je preko pola(pod uslovom da ne moze protivnik da ga pojede na sledece))
    #pojede protivnika na sledece ili na ono tamo

    #bad
    #protivnikm predje preko pola(a mi ne mozemo da ga pojedemo)
    #protivnik moze da nas pojede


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

    #!!!!!!!!!!!!!!!!!!!!!!!!!1
    #TERMINALNI CVOR
    #!!!!!!!!!!!!!!!!!!!!!!!!!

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

    # !!!!!!!!!!!!!!!!!!!!!!!!!1
    # NEEETERMINALNI CVOR
    # !!!!!!!!!!!!!!!!!!!!!!!!!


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


