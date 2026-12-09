from pip._internal.models import candidate

from Filler import *


def connectBoard(state,color=-1):          #kada je -1 tad je za inicijalnu tabelu
    board = state["board"]
    N=state["N"]
    player=state["currentPlayer"]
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
    elif(color <= 15 and color >=0):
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


    return endOfGame

        # "board":board,
        # "N":N,
        # "numColors":numColors,
        # "currentPlayer":currentPlayer    #1 ili 2
      # Odrediti sve dozvoljene boje i formirati sva moguća naredna stanja.


def genState(state,color=-1):

      board=state["board"]
      N=state["N"]                        
      player=state["currentPlayer"]
      numColors=state["numColors"]
      opponent = 2 if player == 1 else 1  
      end=-1                              
      endOfGame=False

      if(color <= numColors and color >=0):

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
      resultState=state
      resultState["board"]=board

      return resultState
    

def gameStates(state):

    candidate_colors = legalMoves(state)

    states = {}

    for color in candidate_colors:
        states[color] = genState(state, candidate_colors.pop())

    return states


