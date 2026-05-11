''' - Representação do tabuleiro
    - Exibição do tabuleiro
    - Entrada do usuário
    - Conversão número → posição
    - Atualizar tabuleiro (jogador)
    - Jogada do computador
    - Verificação de vitória
    - Verificação de empate
    - Loop do jogo '''

board = [[1, 2, 3],
         [4, 'X', 6],
         [7, 8, 9]]

def mostrar_tabuleiro():
    for i, row in enumerate(board):
        print(' | '.join(str(x) for x in row))
        if i < 2:
            print('---------')

def entrada_usuario():
    numero = int(input("Digite um número de 1 a 9 para jogar: "))
    
    while numero < 1 or numero > 9:
        print("Número inválido. Tente novamente.")
        numero = int(input("Digite um número de 1 a 9 para jogar: ")) 
 
    return numero

def converter_posicao(numero):
    linha = (numero - 1) // 3
    coluna = (numero - 1) % 3
    return linha, coluna

def atualizar_tabuleiro(linha, coluna):
   
    board[linha][coluna] = 'O'
    
from random import randrange
def jogada_computador():
        numero_computador = randrange(1, 10)
        linha, coluna = converter_posicao(numero_computador)
        while board[linha][coluna] in ['X', 'O']:
            numero_computador = randrange(1, 10)
            linha, coluna = converter_posicao(numero_computador)
        board[linha][coluna] = 'X'  

def verificar_vitoria(player):
    for row in board:
        
        if row[0] == player and row[1] == player and row[2] == player:
            return True
    
    

    for i in range(3):
        if board[0][i] == player and board[1][i] == player and board[2][i] == player:
            return True
   

    if board[0][0] == player and board[1][1] == player and board[2][2]== player:
        return True
    elif board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    
    return False

def verificar_empate(board): 
    for row in board:
        for cell in row:
            if cell not in ['X', 'O']:
                return False
    return True

def loop_do_jogo():

    while True:
       mostrar_tabuleiro()
       numero = entrada_usuario()
       linha, coluna = converter_posicao(numero)
       atualizar_tabuleiro(linha, coluna)

       if verificar_vitoria('O'):
           mostrar_tabuleiro()
           print("Vitória do usuário!")
           break
       if verificar_empate(board):
           mostrar_tabuleiro()
           print("Empate!")
           break
       
       jogada_computador()
       if verificar_vitoria('X'):
           mostrar_tabuleiro()
           print("Derrota do usuário!")
           break
       if verificar_empate(board):
           mostrar_tabuleiro()
           print("Empate!")
           break
       
       



loop_do_jogo()